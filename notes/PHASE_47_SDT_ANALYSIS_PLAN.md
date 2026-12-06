# Phase 47 — Pre-analysis specification: awareness reports, sensitivity, and decision criterion

**Prepared:** December 6, 2026. **Nature:** Post-publication, **exploratory** analysis of already released behavioral event metadata. This is not an independent preregistration and does not replace Phase 46's earlier frozen primary event audit.

## Purpose

Before attributing a visually reported "seen" event to neural alpha phase, determine whether the public behavioral event records can distinguish **detection sensitivity** from **response criterion**. Participants may say "seen" more often because they detect targets more accurately, because their response bias shifts, or both. This experiment contains target-present and putative target-absent events.

Two external findings motivate this separation: Melcón et al. (2024) reported amplitude rather than phase effects in ds006171's associated tasks; Pilipenko, McGowan and Samaha (2026, eLife DOI 10.7554/eLife.110000.3) reported a phase-dependent sensitivity (d-prime), not decision-criterion effect in a different task.

## Input and boundary

- Use *only* public, de-identified event metadata audited in Phase 46 for **subjects 01–24**. Preserve 25–36 as uninspected internal held-out subjects.
- Use the per-file candidate response-marker sensitivity outputs at 'results/phase46_response_recovery_XX_YY.json'; the original event files and original Phase 46 primary sample remain unchanged.
- **Only no-cue and informative-cue tasks** for this analysis. The available JSON documents 31/32 as target-absent event codes. The noninformative task's apparent 98/99 catches require author confirmation and are **excluded**.
- This is a descriptive statistical **sensitivity analysis conditional on the provisional 124=seen,125=unseen crosswalk**; agreement on the source files is strong, but author confirmation of synchronization remains pending.
- No raw EEG, Hilbert phase, alpha power, new stimulation, physical experience measures, or causal experiments are included.

## Inclusion rule

For each participant and task require at least **350** stimulus-present trials with a single candidate seen/unseen marker or validated prepopulated response and at least **38** documented 31/32 catch trials with a single reported response. Include only participants meeting these rules for **both** no-cue and informative conditions in paired comparisons. Report all exclusions and do not substitute participants. Count a trial only once per unique trial number as in Phase 46's verified event audit.

## Signal detection metrics

For each participant/task, with HITS = reported seen among present, MISS = reported unseen among present, FA = reported seen among absent, and CR = reported unseen among absent, define loglinear-adjusted rates:

\[
\hat H=\frac{\mathrm{HITS}+0.5}{\mathrm{HITS}+\mathrm{MISS}+1},
\qquad
\hat F=\frac{\mathrm{FA}+0.5}{\mathrm{FA}+\mathrm{CR}+1}.
\]

Then

\[
d'=\Phi^{-1}(\hat H)-\Phi^{-1}(\hat F),
\qquad
c=-\frac{\Phi^{-1}(\hat H)+\Phi^{-1}(\hat F)}2,
\]

where \(\Phi^{-1}\) is the standard normal quantile function. Larger d-prime suggests better *behavioral* discrimination under equal-variance Gaussian SDT assumptions. Higher positive c reflects a more conservative "seen" response threshold.

For the paired participants, calculate the participant-average no-cue and informative d-prime and c, and report the **within-participant informative-minus-no-cue mean differences** with paired participant-resampling, 10,000 draws and fixed seed 20261206. The resulting percentile interval is **descriptive**, not confirmatory; publication and codebook were already consulted when designing the analysis.

Also report unadjusted hit and false-alarm rates across participants, separately from the corrected probit calculation. Do not pool per-trial data into a fake population-level independent sample.

## Interpretation restraints

- Task order, attention, fatigue, **adaptive Gabor contrast**, participant-specific thresholds and task-specific stimulus layouts may confound observed differences.
- Labels recovered through raw event codes are **provisional candidates** and are not silently added to the locked original primary analysis.
- Contrasting task d-prime or c does not identify an effect of neural alpha phase. Neither does it prove phenomenal awareness.
- If source codebook or photodiode timing contradicts the assumed event interpretation, mark the analysis invalid and repeat with an explicit revision.
- Future EEG phase study must use genuinely **prestimulus**, post-event-leakage-free phase extraction and strong full-history and power/contrast controls.

## Source materials

1. [Phase 46 frozen event integrity](PHASE_46_REAL_EEG_EVENT_INTEGRITY.md)
2. [Phase 46 candidate response recovery addendum](PHASE_46_EVENT_LABEL_RECOVERY_AND_SDT_READINESS.md)
3. [Author data, ds006171](https://nemar.org/dataset/on006171)
4. [Melcón et al. 2024](https://doi.org/10.1111/psyp.14525)
5. [Pilipenko et al. 2026](https://doi.org/10.7554/eLife.110000.3)
