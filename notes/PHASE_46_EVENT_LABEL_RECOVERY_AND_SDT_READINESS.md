# Phase 46 — Recovery of behavioral response labels in public consciousness-related EEG event records

**Date:** December 6, 2026  
**Project:** Unbounded Aspect Dynamics (UAD)  
**Research status:** **Post-hoc sensitivity addendum** to the already published [Phase 46 frozen event-integrity audit](PHASE_46_REAL_EEG_EVENT_INTEGRITY.md) and [no-cue predeclared protocol](PHASE_46_PREDECLARED_EVENT_AUDIT.md). This addendum validates candidate response-marker crosswalks across all available development tasks but **does not overwrite or change the original locked primary sample**. No raw EEG waveform, neural-phase estimate, causal intervention, or phenomenal-experience observation.

## Main finding: a missing column is not the same as a missing response

The event metadata in OpenNeuro ds006171 (NEMAR on006171) contain (i) a 'subjective_r' value on stimulus-presentation rows and (ii) separate response event rows. The public BIDS codebook identifies response marker **124** as reported *seen* and marker **125** as reported *unseen*. The Phase 45 plan set **participants 01–24 as the development group and 25–36 as held-out**. The held-out subjects' trial outcomes have not been read.

An initial direct scan of stimulus rows in the 24-person development group found many blank 'subjective_r' entries. We inspected the *same public event files* and recovered the missing values by matching the separate event marker to a unique 'trial_number' within the same participant and task.

**Candidate recovery from the original response triggers; no neural-model imputation. The codebook and trial-time alignment await author confirmation:**

| Measurement | Count |
|---|---:|
| Development participant IDs examined | 24 |
| Task event files attempted | 72 |
| Accessible task event files | 70 |
| Stimulus-present event rows with finite Gabor contrast | 25,190 |
| Already populated seen/unseen labels | 21,561 |
| Prepopulated labels concordant with independent 124/125 markers | **21,561 / 21,561** |
| Conflicting original labels and trigger labels | **0** |
| Empty stimulus-row labels | 3,629 |
| Empty labels resolved from exactly one unique raw 124/125 marker | **3,610** |
| Unresolved labels with no uniquely valid 124/125 marker | **19** |
| Stimulus-present trials with an existing label or unique candidate response marker | **25,171** |

This identifies **candidate response markers for 99.48% of initially blank stimulus-row labels**. Under the documented 124/125 code mapping, 99.92% of the 25,190 rows would have a response annotation. However, because those two fields originate from the same underlying recording, this cross-check is **internal source concordance, not independent validation**. Candidate recovered labels must remain separate from the predeclared Phase 46 primary analysis until event-timing and author-codebook questions are resolved.

Importantly, these are **not inferred statements of a person's private subjective experience**; they are the recorded answers to a visibility question. Even complete agreement across event fields does not establish a validated neural consciousness marker.

## Task-level reconstruction

| Task | Accessible files | Stimulus-present rows | Original labeled | Recovered | Still unresolved | Reconstructed seen | Reconstructed unseen |
|---|---:|---:|---:|---:|---:|---:|---:|
| No cue | 24 | 8,636 | 6,788 | 1,840 | 8 | 4,091 | 4,537 |
| Noninformative (50% cue validity) | 23 | 8,278 | 7,134 | 1,137 | 7 | 3,922 | 4,349 |
| Informative (100% cue validity) | 23 | 8,276 | 7,639 | 633 | 4 | 4,060 | 4,212 |
| **Total** | **70** | **25,190** | **21,561** | **3,610** | **19** | **12,073** | **13,098** |

In this explicitly post-hoc candidate-reconstruction sensitivity analysis, the unadjusted seen fraction among reconstructable responses is approximately **47.42%** (no cue), **47.42%** (noninformative cue), and **49.08%** (informative cue). These fractions are descriptive only. Stimulus contrasts were adjusted during the original experiment, participants differ, availability differs by condition, and the three tasks are not a valid randomized causal contrast in this secondary audit. Do not call a 1.7-percentage-point difference an attention or consciousness effect.

The missing task files were participant **01 informative** and participant **02 noninformative**. They were not substituted with test-group recordings.

## Why the initial missing-label interpretation changed

Before reconstructing raw response events, 16 accessible files had missing labels concentrated in a single suffix of the stimulus sequence: a block of valid 'subjective_r' values at the beginning followed by blank values to the end.

A response-marker cross-check showed that **124/125 triggers continue after the apparent label truncation**. For example, in participant 03 noninformative-cue data, only the first 6 of 360 stimulus rows have a populated label, but **353 of the 354 subsequent blank labels are reconstructable** from unique response markers. Similarly, the no-cue task for participant 16 has just 31 prepopulated labels but **328 of the 329 blank labels are reconstructable**.

This is **consistent with partial annotation propagation or a table-generation alignment problem**, not necessarily with participants failing to answer. Its exact origin remains undetermined. The original TSVs should remain unchanged; downstream analyses should retain flags for reconstructed versus originally recorded-at-stimulus values. This addendum corrects the *interpretation* of the 3,629 blank fields as not necessarily missing human responses; it **does not retroactively replace** the frozen complete-case primary analysis.

### Additional field-format issue

The 'sample' column in these public event files is not consistently represented as a conventional numeric string: the initial development scan recorded **5,410 nonnumeric field values**, including single-character Unicode symbols in low sample ranges. For the behavioral audit, we did **not use or reconstruct 'sample'**. A future waveform pipeline must independently confirm corrected stimulus onset and photodiode/trigger synchronization, ideally with the dataset authors, instead of treating the mixed-format values as reliable sample numbers.

### Cue and catch-code ambiguities

- The inspected public BIDS JSON documents present Gabor codes 11, 12, 21, 22, catch codes 31/32, and response codes 124/125.
- The **noninformative-cue** event files instead contain present Gabor codes **101–104 and 111–114**, with apparent catch codes **98 and 99**. These code meanings should not be guessed solely from filename/task type. They remain **provisional** until an author-provided codebook explains them.
- The JSON also describes event marker **128** as a photodiode-timing correction. The precise synchronization procedure must be resolved before calculating neural prestimulus phase.

Candidate-catch results have been recorded as QA outputs, but are not yet used to claim signal-detection sensitivity or criterion differences.

## Scientific implications for the UAD hypothesis

The central hypotheses from Phase 45 still stand as **unproven**:

1. Does true prestimulus alpha phase predict the *reported visibility* of a target after controlling for alpha power, individualized contrast, attention, trial ordering, response criterion, and reference/artifact effects?
2. Can any such effect be separated from a shared cause rather than misinterpreted as a **causal phase mechanism**?
3. Do no-target catch-trial reports support a change in sensory sensitivity (signal detection \(d'\)), decision criterion (\(c\)), both or neither?
4. Would independent waveform replication or a selective intervention establish that phase is necessary for perceptual access? Even that would **not automatically explain why experience feels like anything**.

The 2024 Melcón et al. study reported alpha-amplitude rather than alpha-phase effects in this paradigm. In contrast, Pilipenko, McGowan and Samaha (2026) reported phase-dependent signal-detection sensitivity and sensory tuning in a different design using repeated target-present and target-absent trials. These published results should **not** be conflated or presented as a finding made by UAD.

**Useful Phase 47 design:** After verifying the 98/99 catch codes and stimulus timing, use validated response triggers to estimate per-participant hit and false-alarm rates, stratified by contrast and cue, and then align actual neural waveforms to correctly timed events. Require strong power/history baselines and independent validation of any phase signal. Raw waveforms are still unavailable in the current runtime.

## Reproducibility and provenance

- [Python 3 reference implementation and self-test](../reproducibility/phase46_recover_event_labels.py). The event parsing was independently executed against the public TSVs through the connected GitHub data interface; the standalone Python program is provided for users to rerun against a downloaded BIDS clone. Python self-test execution is **not** separately claimed here.
- [Initial development event audit](../results/phase46_development_summary.json) — intentionally preserves the *pre-reconstruction* missingness counts.
- [Run-length missingness audit](../results/phase46_missingness_runs.json) — verifies contiguous missing-label suffixes.
- [Corrected response-label recovery summary](../results/phase46_response_recovery_summary.json) — authoritative current total.
- Per-four-participant provenance files:
  - response recovery: 01_04, 05_08, 09_12, 13_16, 17_20 and 21_24, in the 'results/' directory.
  - original pre-recovery scans: same participant windows, in the 'results/' directory.
- Each per-file event audit records the source GitHub blob SHA. These Git SHA-1 object identifiers establish which repository file versions were inspected; they are not cryptographic attestations of the external scientific truth.

If the original dataset's authors clarify code meanings or identify a conversion problem, record an explicit revision. Never silently overwrite an earlier analysis that implied lost responses.

## Sources

1. Dataset: https://nemar.org/dataset/on006171 (CC0, OpenNeuro ds006171, DOI 10.18112/openneuro.ds006171.v1.0.0).
2. Public event codebook and development data: https://github.com/nemarDatasets/on006171
3. Melcón et al. (2024), *Perception of near-threshold visual stimuli is influenced by prestimulus alpha-band amplitude but not by alpha phase*, Psychophysiology. https://doi.org/10.1111/psyp.14525
4. Pilipenko, McGowan & Samaha (2026), *Alpha-band phase modulates perceptual sensitivity by changing internal noise and sensory tuning*, eLife. https://doi.org/10.7554/eLife.110000.3
5. Earlier UAD plan: [Phase 45 causal identifiability](PHASE_45_CAUSAL_PHASE_IDENTIFIABILITY.md).

**Transparency:** Independent academic review has not validated this work; UAD did not collect new human recordings, and its experience variable remains explicitly unresolved.
