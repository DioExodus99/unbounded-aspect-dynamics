# Phases 14059–14158 · What does a dream report measure?

This is a secondary analysis of published UAD forecasts. Earlier overall scores and the report inventory were available when the design was chosen. This protocol fixes the new comparisons before their calculation.

## Evidence and outcomes

The Zhang/Wamsley v1 study asked for open descriptions. Two judges assessed recalled mental content. Its category for a response without content combines possibilities that a separate question about the impression of dreaming could distinguish. The Oudiette/Lacaux v1 study coded three outcomes. Verify both descriptions against the original archives. Use public methods as the source of attribution. [Zhang/Wamsley deposit](https://doi.org/10.6084/m9.figshare.22226692.v1) · [Oudiette/Lacaux deposit](https://doi.org/10.6084/m9.figshare.22210684.v1) · [DREAM harmonization rules, Table 2](https://doi.org/10.1038/s41467-025-61945-1)

Use the report and archived prediction tables in results/ion_action at commit 677facf7b4929557e6db8a43f02db9263d89b3a9. Score only records with observed report codes. Treat code 2 as reported content in either study. In the Zhang/Wamsley ambiguity analysis, code 2 is fixed affirmative and each code 0 may receive either hypothetical answer to a question about any experience. These alternatives express uncertainty about reporting. They do not measure an individual's subjective state. Count absent three-way classifications as unmeasured. Keep genuinely missing records distinct.

## The 100 comparisons

| Phases | Fixed design |
|---|---|
| 14059–14108 | 2 target cohorts × 5 subsets × 5 feature configurations. Score previously frozen, cross-cohort probabilities of **reported content** in matched ordinary and square-root sphere coordinates. |
| 14109–14158 | Zhang/Wamsley as target, Oudiette/Lacaux as training cohort. For 5 subsets × 5 configurations × 2 comparators, bound the paired Brier difference for a hypothetical **any-experience report**. Compare the sphere forecast with the matching ordinary forecast and with the stage/eye baseline. |

Subsets, in order, are all available stages, wake, N1, N2 and N1+N2. The fifth pools the two represented non-REM stages shared across studies. The all-stages analysis also retains N3 and REM where available. For each subset use late window, two-window mean, unsigned change, signed change and signed change with target windows reversed. The reversed target is a time-order control. All measured-content comparisons also retain the stage/eye baseline. Define score differences as sphere minus comparator, with smaller better. Average first within each participant and then across participants in the target subset. Give paired 95% percentile intervals for the measured-content sphere-minus-ordinary difference from 5000 resamples of participants, keeping predictions fixed. These are descriptive, overlapping comparisons. The two primary descriptive comparisons use all stages and signed change.

For bounds, take the lower and upper paired differences per ambiguous record using the same hypothetical label for both models, before weighting. A strict win requires the upper bound to be below zero. A strict loss requires the lower bound to be above zero. For context compute episode counts and fractions with a separate episode-weighted denominator. Map the two readings (fraction reporting content, fraction reporting any experience) into the Phase 1353 DNE sphere at the permissible endpoints. Check inverse recovery and the unit norm. The range shows what the observed coding allows. Neither its midpoint nor its arc length estimates the missing labels.

## Checks

Reconcile measured-content all-stage scores to the prior publication. Enumerate an actual small ambiguous subgroup to check sharp bounds for both comparators. Check counts, group weights, seven perspective questions for every phase and reproducibility from the committed inputs. Use archive descriptions without publishing private messages or participant narratives.
