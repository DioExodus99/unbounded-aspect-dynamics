# Phase 41 — Development-set event integrity and the next biological test

**Follow-up.** Phase 352 resolved code 58 as an invalid response, verified participant 27’s ten experimental blocks and reconciled the development marker counts. [Read the paired behavioral and EEG audit](PHASE_352_BEHAVIOR_EEG_ALIGNMENT.md)

**Date:** 2026-12-05  
**Status:** completed public **human experimental-event metadata audit** (22 participants); synthetic executable verification inherited from Phase 40; **no real EEG waveform modeling**. This is a discovery-preparation report, not a consciousness result or publication.

## Research purpose

Test whether short-latency temporal descriptors of posterior EEG predict a participant's **reported perception** of a present, near-threshold visual stimulus above (i) orientation and recording confounds, (ii) time-collapsed state summaries, and (iii) strong conventional time-resolved baselines. Consciously seeing a stimulus is operationalized as a report, not directly measured phenomenal experience.

## Dataset and provenance

- **Original study:** Rodríguez-San Esteban, González-López & Chica, *Scientific Reports* 15, 7888 (2025), DOI: https://doi.org/10.1038/s41598-025-92490-y.
- **Data:** ds005273 on OpenNeuro; NEMAR mirror `nemarDatasets/on005273` on GitHub, CC0.
- **Authors' event-code source:** https://github.com/rodriguez-p/EEGConsciouslySeenUnseen/blob/main/scripts/1_preprocessing/run_preprocessing.py
- **Files inspected:** 22 BIDS `events.tsv` files from subjects 10–32 inclusive, except subject 17, whose event file was unavailable through the GitHub mirror. Each included file's Git blob hash and public URL are recorded in `development_event_audit.csv`.
- **Frozen test group:** subjects 33–42, whose event labels and neural signals were **not examined**. The dataset browser separately flags availability issues affecting subjects 37 and 41; structural availability information is not outcome inspection.

The reference script identifies trigger 10 as the Gabor event, code 71 as the experimental block, 70 as localizer, and trial results **55=present/seen, 59=present/unseen, 56=absent/unseen, 57=absent/seen**. Original `trial_type` strings contain those trigger codes; the BIDS `value` column uses a different numeric mapping.

## Results of real event-log audit

| Quantity | Count |
|---|---:|
| Event logs inspected | 22 |
| Experimental trial markers | 13,181 |
| Present, reported seen | 3,993 |
| Present, reported unseen | 4,301 |
| Absent, accepted outcome label | 4,148 |
| No accepted outcome label | **739** |
| Unclassified trials containing trigger 58 | 738 |

The label-only present-stimulus reported-seen fraction is **3,993/8,294 = 48.14%**. This pooled fraction is not a conscious-state probability or a measurement of subjective experience.

**High-impact data-quality findings:**

1. `sub-26` had **575/600 (95.83%)** experimental markers without any of the accepted outcome codes. Only 18 present trials had accepted labels (11 seen, 7 unseen). The participant cannot support a balanced seen/unseen classification test under our pre-specified minimum-trial rule.
2. `sub-12` had **105/600 (17.5%)** such trials. We cannot assign them seen/unseen status by assumption.
3. `sub-17` had no event file in the inspected GitHub mirror. Missing event files and missing EEG waveforms must be recorded separately.
4. Among 21 usable development participants with **at least 30 labeled trials in each class and >=100 total labeled stimulus-present trials**, reported-seen proportions ranged from **11.25% to 71.5%**. Six had an absolute first-half versus second-half seen-rate shift >=20 percentage points. These descriptive differences may reflect threshold titration, attention, drift, task response criterion, or other factors, not necessarily consciousness changes.
5. Most of the 739 unclassified trials are concentrated in `sub-26` and `sub-12` (680 combined). Any analysis pooling all labeled trials without a transparent exclusion audit could misrepresent how much data were available.

All values in this section derive from real public event records, not generated labels or EEG voltages. Check `development_event_audit.csv` for per-subject counts and file hashes. The script `build_phase41_audit.py` reproduces summary statistics from that audit table and checks that counts sum exactly.

## Source-data caveats that change the analysis strategy

- **Do not equate accepted labels with ground truth:** code 58 is unresolved. We have requested clarification from the original corresponding author. Unknown codes must remain unknown.
- **Do not conflate decoder performance with experience:** reports are susceptible to response bias and memory/attention confounding. The original study decoded awareness-related responses and noted that weaker information was sometimes retained during unseen processing; we are not discovering this for the first time.
- **Do not confuse useful temporal features with mathematical novelty:** conventional full-history models receive the same measurements and can contain all the information represented by UAD's compressed temporal descriptors.
- **Do not confuse a filtered temporal proxy with causal identification:** passive EEG data cannot establish which molecular or neural circuit causes experience. Electrical recording alone does not directly measure molecular kinetics or energy use.
- **Existing preregistration:** Phase 40 was a local protocol freeze, not an OSF preregistration. Phase 41 clarifies inclusion criteria and missing-data handling **before real EEG waveform evaluation**. This amendment must remain visible alongside Phase 40 rather than silently replacing it.

## Decision gate before human EEG decoding

1. Confirm the role of code 58 and any behavioral synchronization keys from the original author's experimental source; do not recode by intuition.
2. Obtain the real BrainVision `*.vhdr`, `*.vmrk`, `*.eeg` files and `*_events.tsv` for **one development participant** (e.g. `sub-10`), verify their checksums and label timing, then perform a pilot that does **not** produce a confirmation claim.
3. Inspect EOG/channel references, waveform units, artifact rejection, sampling rate, and time-locking. Report conditions separated by stimulus presence, orientation and availability of response.
4. Use the pre-declared 9 posterior channels and 50–300 ms interval, evaluate time-collapsed and time-resolved conventional predictors, and **also** include a comparably flexible nonlinear full-history comparator as a sensitivity analysis. Do not claim UAD has a unique advantage over an underpowered baseline.
5. Validate using participant-grouped cross-validation on **development participants only**, include negative-control labels, time reversal, within-trial phase or order surrogates, recording-time nuisance measures, and artifact stratification. Protect the final test group from model selection.
6. Before accessing final test data, document which participant recordings are physically obtainable. Substitution or dropping preselected participants after looking at outcomes invalidates the frozen confirmatory split; if fewer than eight usable final participants remain, label the effort feasibility-only and reserve an independent dataset for genuine confirmation.

## Independent replication design (preliminary)

The public NEMAR/OpenNeuro dataset **on006171 / ds006171**, described as near-threshold visual detection under **no-cue, noninformative-cue and informative-cue** conditions, is a candidate *separate* replication dataset. Its manipulation of attention/cue validity makes it useful for challenging a predictor that actually tracks attention or task expectation instead of awareness. A subject-level harmonization protocol would need to establish task equivalence, EEG channel overlap, permitted use, codebook mappings and stimulus timing **before** analyzing outcome data. Do not assume the UAD score transfers across paradigms without those controls. Source: https://nemar.org/dataset/on006171. This dataset has not been downloaded or analyzed here.

## What we can and cannot currently conclude

**Established here:** The experiment's available development metadata have substantial between-participant differences in reported visibility and nontrivial missing labels. This is a real constraint on predictive model design and data interpretation.

**Not established:** That temporal EEG features predict reported visibility, improve on conventional models, or constitute/process consciousness. We did **not** obtain raw EEG waveforms in this runtime (outbound S3 and container network access failed). We also did not perform any new biological intervention or contact an additional professor about this new audit—one precise codebook inquiry to the corresponding author is already pending.

## Sources

1. https://doi.org/10.1038/s41598-025-92490-y
2. https://openneuro.org/datasets/ds005273/versions/1.0.0
3. https://nemar.org/dataset/on005273
4. https://github.com/rodriguez-p/EEGConsciouslySeenUnseen/blob/main/scripts/1_preprocessing/run_preprocessing.py
5. https://github.com/openneuro-py/openneuro-py (selective, resumable download)
