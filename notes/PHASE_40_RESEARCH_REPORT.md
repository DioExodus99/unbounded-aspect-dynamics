# UAD Phase 40 — First human-dataset audit and reproducible EEG protocol

**Status on December 5, 2026:** authentic *human experimental event metadata* inspected; EEG analysis software validated with **synthetic** recordings; **zero actual human EEG waveforms tested**; author clarification requested. No consciousness mechanism or new law discovered in this phase.

## Executive result

The first real-data task is not to test a fancy equation. It is to **identify what constitutes a valid trial and verify which experimental outcome a recorded stimulus belongs to**. By recovering trial classifications using the primary study's released Python code, we can inspect the metadata and quantify missing/unclassified trials without inventing labels. Six participants were audited for development/quality control, while the proposed final evaluation subjects have been kept uninspected.

### Authentic event-record findings

| Public participant | Experimental markers | Present/seen (55) | Present/unseen (59) | Absent reports (56/57) | Unclassified |
|---|---:|---:|---:|---:|---:|
| sub-10 | 600 | 248 | 151 | 200 | 1 |
| sub-11 | 600 | 45 | 355 | 200 | 0 |
| sub-12 | 600 | 187 | 145 | 163 | **105** |
| sub-15 | 600 | 246 | 154 | 200 | 0 |
| sub-20 | 600 | 240 | 159 | 200 | 1 |
| sub-27 | 607 | 140 | 262 | 202 | 3 |
| **Totals across six** | **3,607** | **1,106** | **1,226** | **1,165** | **110** |

Counts were computed from the **public** BIDS files in `nemarDatasets/on005273`, using the code mapping of the **original authors**, not predicted from our UAD model. The data are not representative of the full 33-person sample because these six subjects were selected for exploratory QA. The six subjects yield **2,332** identified stimulus-present seen/unseen trials and a **47.4%** pooled seen rate, similar in order of magnitude to the published experimental seen fraction (49%). This is a basic check of coding plausibility, not an independent scientific replication. The original authors' result includes all participants, not merely these six.

**Issue requiring source clarification:** subject 12 has 105 experimental trial intervals without one of the four accepted outcome markers (55/56/57/59). Subject 27 has 607 experimental markers and 240 localizer markers rather than a nominal 600 and 300. These differences may result from task resumption, exceptional events, or other legitimate acquisition details; **do not assume data corruption or infer subjective unresponsiveness**. The corresponding author has been asked for the authoritative label/synchronization instructions.

## Existing published human EEG results (not ours)

Rodríguez-San Esteban, Gonzalez-Lopez & Chica (2025), *Scientific Reports*, DOI **10.1038/s41598-025-92490-y**, reported that features of EEG signals distinguished seen/unseen processing and that time-frequency representations, especially theta-band activity, helped decoding. Their work motivates a new out-of-sample challenge, but their published results are not a validation of UAD.

## What is now executable

1. `phase40_events.py` reconstructs trial conditions and reports all excluded/missing codes. Missing codes are never replaced with inferred `seen` or `unseen` reports.
2. `phase40_extract_eeg.py` will read selected BrainVision files (`.eeg/.vhdr/.vmrk`) and extract only accepted present-stimulus experimental trials from nine prespecified posterior EEG channels, within a fixed early response interval. It uses lazy per-window loading rather than loading the entire 44.4-GB dataset in memory.
3. `phase40_compare.py` keeps entire participants separate during model selection; holds out `sub-33` to `sub-42` for a final test; compares a nuisance baseline, a time-collapsed EEG baseline, the fixed UAD temporal features, and a stronger conventional time-resolved EEG baseline. It reports participant-level paired log-loss differences and uncertainty rather than mere apparent accuracy.
4. `phase40_selftests.py` constructed small synthetic BrainVision files and verified the complete extraction path, channel/time shape, label recovery and signed time-reversal identities.
5. A random-label synthetic negative control did **not** show a credible UAD improvement. UAD-vs-state improvement was **−0.00273** nats per held-out observation using the mean participant loss contrast (cluster bootstrap 95% interval **[−0.00832, +0.00218]**), and the UAD-vs-time-resolved improvement was **+0.00072** (interval **[−0.03002, +0.03581]**). These values are *synthetic software-check results*, never human accuracy estimates.

## Key methodological insight

A temporal feature may better predict *reports* but still fail to isolate experience: it can track signal contrast, attentional state, motor preparation, adaptation, recording artifacts, or an incomplete comparator. And if a sufficiently complete classical model receives the same input history, it can represent the same information. Therefore, UAD's potential contribution is **practical compact encoding or predictive robustness**, not a magical new class of physical information. The process-versus-property question remains open until rivals specify distinguishable experiments.

## Actual next empirical step

Download participant EEG files for the chosen development cohort; verify behavioral responses/contrast against the original OSF records; run the frozen preprocessing without looking at held-out participants; then obtain ten final held-out participants and evaluate the fixed comparison exactly once. A failure is a useful result and should remain in the record.

**External academic action:** an email seeking technical clarification of trial coding and synchronization was sent to the paper's corresponding author (`prodriguez@ugr.es`). Gmail confirmed the send action; delivery and a response are not confirmed.

## Sources and provenance

- [Rodríguez-San Esteban et al., Scientific Reports (2025)](https://doi.org/10.1038/s41598-025-92490-y)
- [OpenNeuro ds005273 v1.0.0](https://openneuro.org/datasets/ds005273/versions/1.0.0)
- [NEMAR on005273](https://nemar.org/dataset/on005273)
- [Original authors' analysis code](https://github.com/rodriguez-p/EEGConsciouslySeenUnseen)
- [Authors' event-recoding script](https://github.com/rodriguez-p/EEGConsciouslySeenUnseen/blob/main/scripts/1_preprocessing/run_preprocessing.py)
- [Authors' behavioral and task files](https://osf.io/rgk8w)
- `phase40_verified_event_audit.json`: counts, source Git blob hashes, and fixed experimental trigger definitions.

**Research integrity statement:** The dataset is real, the event-log audit is real, the EEG **decoding is not yet done**, and the synthetic control is strictly a software test. No human-subject experiment was performed by this project.