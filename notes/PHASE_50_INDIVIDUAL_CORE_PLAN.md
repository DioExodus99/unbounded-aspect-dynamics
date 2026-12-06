# Phase 50 — Individuality and the proposed core of consciousness

Joe Lewis proposed that conscious experience is isolated to each individual and asked whether it has a core. We record this as a hypothesis about the subject to whom an experience belongs. A core might mean a persistent organizing process or a particular anatomical structure. The existing task measures reports about visual targets and does not identify a subject of experience, a specific structure, or communication of experience between people.

## A narrower measurement question

A pooled analysis can miss a phase–report relationship if people have different preferred phases. Does a person's own early-session EEG–report relationship improve prediction of their later reports, compared with both a common model and an equally sized adjustment learned from somebody else? This is one test of a stable individual difference. A general core need not be expressed in 10 Hz posterior EEG. Ordinary sensory, physiological, measurement, and response differences can also yield a positive result.

## Fixed development analysis

Use the 24 no-cue participants and the Phase 49 onset-checked trial set. Leave subjects 25–36 untouched. Sort each person's eligible trials by photodiode time. Use the first floor(N/2) trials for calibration, and the remainder exclusively for evaluation. Check that the EEG windows on either side of the split do not overlap. Do not choose a frequency, electrode, window or penalty by inspecting performance.

1. Fit the Phase 48 twelve-column shared probit model (including phase and phase-by-target terms) on pooled early trials, scaling covariates from those trials only.
2. Using only each person's early trials, estimate adjustments to the latent intercept and target-presence coefficient. Keep this personal baseline fixed for all subsequent comparisons. All personal adjustments use a zero-centered ridge penalty of 16 per coefficient (objective adds 8 times the squared coefficient norm).
3. Estimate personal phase adjustments conditional on this baseline. Fit a two-term model with sine/cosine and a four-term model adding their target-presence interactions. Evaluate each on the same person's later trials. Positive gain is a reduction in mean log loss. The primary gain compares the four-term personal phase model to the calibrated baseline. The secondary gain compares four terms to two.
4. Keep each person's calibrated baseline, but attach each other person's four phase coefficients in turn. Compare own phase coefficients with the mean score of the 23 other assignments. This checks whether any predictive advantage is specific to identity under this recording setup. It is descriptive, since people can differ in reliability and trial count.
5. Average scores with equal participant weights. Report paired descriptive 95% intervals from 10,000 participant bootstrap resamples (seed 50), participant improvement counts, calibration/evaluation sizes, and evaluation false alarms. These intervals condition on fitted shared parameters. Run a positive-control simulation where the preferred phase genuinely differs by person. Do not treat an absent predictive gain as an equivalence test.

A stable mechanistic core would require convergent evidence across sessions, tasks and independent measurements, plus a way to separate sensory/report changes from changes in the unity or continuity of experience. This experiment addresses within-session prediction only.
