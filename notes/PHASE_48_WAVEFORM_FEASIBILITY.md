# Phase 48 — First development waveform and event-timing audit

**Status:** Development feasibility run on one public human EEG recording. No phase-versus-report model was fitted. The Phase 48 protocol remains prospective for that analysis.

## Repository and archive audit

The public main branch was inventoried at `d1cd53e8d7f27ab8cf8e0e6a4b4787a6b361f660` (105 tracked files, 137 commits, six open review issues, no pull requests returned). The older packaged archive contains 42 historical ZIPs and 18 PDFs that the public index lists as inventory references. Standalone artifacts for Phases 10, 11, 16, 17, 19 and 29 were previously recorded as missing. Phases 40–41 audited `ds005273` event metadata. Phases 46–47 audited and analyzed `ds006171` event records. The Phase 47 script reproduced 23 paired development participants, a cue difference in d′ of +0.0085 and a descriptive 95% bootstrap interval of [−0.1834, +0.2166] to published precision. Its output schema and last decimal places differ from the checked-in JSON. The saved Phase 48 package contained the protocol and synthetic leakage fixtures, which passed on rerun.

## Development waveform

Source: [OpenNeuro ds006171 v1.0.0 / NEMAR on006171](https://nemar.org/dataset/on006171), DOI [10.18112/openneuro.ds006171.v1.0.0](https://doi.org/10.18112/openneuro.ds006171.v1.0.0). Downloaded the sub-01 no-cue BDF and matching events TSV from the public OpenNeuro S3 bucket. The BDF is 444,174,592 bytes and contains 1,028,096 samples at 1,024 Hz across 144 recorded channels including auxiliary channels and Status. Subjects 25–36 were left unopened.

The pilot interpreted 1,179 sample fields as numeric (including scientific notation) and 74 as single Unicode code points, then used one-based indexing for both forms. A row passed when the resulting index lay within one sample of the rounded onset and the low Status byte began the stated trigger at that exact index. The onset-only exact-edge approach had matched 1,223 rows. Combining the fields matched 1,249 of 1,253. Four rows failed the combined rule. No fallback or label repair was applied. This is evidence of an encoding issue in this export and a reproducible way to cross-check it against the BDF. The rule needs validation across other development recordings.

| Timing check | Present | Catch |
|---|---:|---:|
| Trial targets | 360 | 40 |
| Verified target and unique same-trial code 128 within 100 ms | 359 | 40 |
| Also had one verified 124/125 response that agreed with the existing label | 358 | 40 |

The observed target-to-photodiode delay was 39–57 samples. The script computed 399 finite 10 Hz complex coefficients using only EEG from approximately −800 to −100 ms relative to the verified code 128 edge. This engineering check used a fixed Hann taper and eight posterior electrodes selected by the standard BioSemi montage geometry. It does not validate single-trial phase reliability or select the estimator for inference. No waveform or trial-level features are deposited here.

## Reproduce

With Python 3.12, NumPy 2.3.5 and MNE 1.13.2, download the two public inputs and pass their local paths in the following order.

```bash
base=https://s3.amazonaws.com/openneuro.org/ds006171/sub-01/eeg/sub-01_task-nocue
curl -fLsS "${base}_eeg.bdf" -o sub-01_task-nocue_eeg.bdf
curl -fLsS "${base}_events.tsv" -o sub-01_task-nocue_events.tsv
python reproducibility/phase48_waveform_qc.py sub-01_task-nocue_eeg.bdf sub-01_task-nocue_events.tsv
```

See the [aggregate output with input SHA-256 digests](../results/phase48_sub01_waveform_qc.json).

## Phase 48 analysis boundary

Validate the timing and sample interpretation across development recordings, reconcile actual montage and artifact handling, and lock the modeling rules before opening the final holdout. The report-prediction comparison and the sensitivity comparison are distinct estimands. For a trial-level signal-detection model, include both present and catch trials and model phase main effects and phase-by-target-presence interactions jointly, with contrast terms for present trials. Assess uncertainty at participant level. Compare against alpha power and a conventional history model with identical time access. The [independent eLife study](https://doi.org/10.7554/eLife.110000.3) provides [public data and code](https://osf.io/eup3s/) for a separate comparison.
