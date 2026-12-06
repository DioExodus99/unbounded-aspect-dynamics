# Phase 46 — Frozen behavioral-event audit (before reading participant outcomes)

**Protocol declared December 6, 2026. Exploratory, not preregistered externally.**

## Motivation

Phase 45 established that correlational neural phase effects may reflect alpha power, excitability, attention, or reporting rather than a cause of phenomenal consciousness. We will audit the **real event logs** of [OpenNeuro ds006171](https://openneuro.org/datasets/ds006171) / NEMAR on006171 before attempting an EEG phase test. The 2024 original publication already reports the overall amplitude-versus-phase findings, so this is **not independent blinded confirmation**.

## Lock and data boundary

- **Development only:** participant directories sub-01 through sub-24; analyze any published event TSV files for tasks 'nocue', 'noninformative', and 'informative'.
- **Reserved and not inspected:** participant directories sub-25 through sub-36, including behavioral labels, event rows, and EEG. These remain untouched for the specified Phase 45 internal held-out protocol.
- Do not silently replace missing tasks, participants, ambiguous labels, or response fields. Report them as missing/unclassified, not 'unseen'.
- No raw EEG waveforms; no participant-level alpha power or phase results. No novel consciousness mechanism can follow from this audit.

## Event parsing and exclusion decisions (fixed before reading data rows)

The public BIDS TSV headers are 'onset', 'duration', 'trial_type', 'sample', 'value', 'trial_number', 'gabor_contrast', 'subjective_r', 'objective_r'. The public JSON codebook defines present-stimulus Gabor events 11,12,21,22; catch events 31,32; subjective report 0=unseen, 1=seen, and a photodiode marker 128 requiring delay correction for future onset analyses.

1. Identify eligible integer **trial_number** keys from trial rows; compare all appearances of the same key within one participant/task. Treat missing trial numbers as not attributable to a specific trial and record them separately.
2. For a trial to be classified as **present** it must have exactly one distinct present-stimulus event code 11/12/21/22 and no catch code; classify as **catch** only if exactly one distinct catch event code and no present code. Multiple distinct present codes or mixed present/catch are ambiguous and excluded from contrast/outcome analysis.
3. A subjective outcome is usable only if precisely one distinct value in {0,1} appears in the trial's non-missing subjective_r entries. If none, report missing; if both, report conflicting. Do not treat blank, 'n/a', or other codes as unseen.
4. For present trials, require precisely one finite, nonnegative distinct gabor_contrast value to analyze contrast. Report absent or conflicting contrast values separately. Distinct numeric values are compared after numeric parsing with tight absolute tolerance <=1e-10 for repeated rows. Contrast **is not inferred** from EEG sample time or from label.
5. Record the trial's task/side/orientation from the event code, and condition/event counts. Do not infer awareness from objective correctness; objective response is supplementary only.
6. Photodiode code 128 is a marker, **not** a new trial or awareness label. This audit does not compute neural onsets: before waveform analysis, independently verify alignment to the correct photodiode-corrected event.

## Predeclared summary outputs

- Availability matrix for 24 subjects × 3 tasks; raw event-row count, distinct trial counts, eligible present/catch counts, missing or conflicting labels, duplicate codes, contrast availability; errors and omissions as recorded.
- **Primary descriptive audit**: visible/unseen response rates among eligible stimulus-present trials, per task and participant, with overall pooled counts clearly labeled descriptive.
- **Confound probe 1**: within each participant × task × hemifield having both response classes and at least 8 eligible trials, split on the *within-stratum median Gabor contrast*; compare seen proportions in strictly lower versus strictly higher contrast halves (drop median ties), then report the median of stratum differences and number of strata. This is an **association**, not a causal contrast manipulation; online contrast staircase may depend on earlier reports.
- **Confound probe 2**: within each participant × task, sort valid present-stimulus trials by trial_number and compare first vs second half seen rates. Interpret drift only descriptively (cue, sensory adaptation, criterion, and online calibration may all affect it).
- **Catch-trial diagnostic:** proportion reporting 'seen' in classified catch trials (false alarms), per task; not a direct measure of consciousness.
- No significance claims, optimized hyperparameters, or post-hoc selective participant exclusions from these outputs. Changes require separately marked amendments.

## Biological analysis remains future work

If event-log parsing is valid, next acquire raw EEG waveforms lawfully, verify alpha oscillatory signal and EOG, derive phase solely from pre-event samples, and compare with conventional full-history and power models with participant-held-out validation. This audit cannot establish the origin or existence of subjective experience.

**Provenance**: Dataset DOI 10.82901/nemar.on006171, associated Melcón et al. (2024), DOI 10.1111/psyp.14525. Original event TSV header and codebook were inspected prior to writing this audit plan. Individual trial outcomes were not inspected before this commit.
