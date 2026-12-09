# Phases 19173–20172 · One test per question

The accompanying catalog fixes 1,000 separate primary questions before scoring. Each test has a distinct combination of source system, target outcome, observation or observation pair, and decision rule. Every phase can be rerun separately. Observations, analytic designs and datasets are deliberately shared. Distinct hypotheses do not make 1,000 independent experiments.

Ten systems each contribute two named outcomes. For each outcome, five candidate observations give five rate contrasts, five necessity tests, five sufficiency tests, ten joint enrichments, ten sign reversals, ten ordinary versus spherical forecast tests, and five conditional resolution tests. All 50 are separate propositions. Angle-based forecasts use a calibration sample separate from the evaluation cases. No thresholds are selected from evaluation outcomes. Generate the manifest with catalog.manifest().

## Decisions

- Rate contrast asks whether the event fraction with the observation exceeds the fraction without it. Require at least five cases in each group.
- Necessity and sufficiency test opposite logical directions. One opposing case is decisive. With no exceptions require at least five applicable cases for an affirmative archive answer. Always give the denominator and a witness when one exists.
- Joint enrichment requires both clues together to have a strictly higher event fraction than each one-clue-only group. Require five cases in each of the three groups.
- Sign reversal requires the first clue's risk differences at the two levels of the second clue to have strictly opposite signs. Require five cases in each of four groups.
- For each clue value use the calibration fraction (events + 0.5)/(cases + 1). Compare the arithmetic mean of two such probabilities with sin² of their average arcsin-square-root angle using evaluation Brier error. At least five evaluation cases and five calibration cases at each used clue level are required. Differences within 10⁻¹² count as ties. Also report calibration-frequency Brier error.
- Conditional resolution asks if a mixed group defined by the other four clues can be divided into two pure, opposite-outcome groups by revealing the fifth clue. Require five cases in each child. If no eligible mixed group exists, label the test insufficient. This is retrospective sample-level identification.
- Exact fractions decide frequency ties. Report affirmative, negative, tie and insufficient support explicitly. These are descriptive decisions or finite-model certificates. There is no p-value screen and no claim of independent replication. Point to the existing source for interpretation, nesting and cohort limitations. Calibration/evaluation splits and complete vocabulary are fixed in catalog.py.
- Hashed splits assign the even last bit of SHA-256 of the UTF-8 domain name, a slash and the canonical configuration key to calibration. Complementary inputs, duplicate decoded probe columns and duplicate question specifications are audited. Supply method-specific evidence, support, an independent verifier and the eight perspective prompts for each phase.
