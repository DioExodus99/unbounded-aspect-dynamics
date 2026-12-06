# Phase 46 — Minimum viable real EEG waveform acquisition plan

**Status: instructions verified against the public NEMAR dataset page. These commands have NOT been executed here and no EEG waveforms have been analyzed.**

## Why one recording first?

Dataset [on006171](https://nemar.org/dataset/on006171) has 36 participant directories and dozens of multi-channel recordings; a full download is large. The first development recording, `sub-01_task-nocue_eeg.bdf`, is a suitable **feasibility sample**, not a confirmatory test. The frozen Phase 45 held-out subjects 25–36 must remain untouched for model selection.

## Option A — NEMAR command-line client

Follow the [official CLI installation instructions](https://docs.nemar.org/) for your operating system, then request just one development subject and task:

```bash
nemar dataset download on006171 --subjects sub-01 --tasks nocue
```

The NEMAR dataset page documents `--subjects` and `--tasks` filters. The returned path depends on client setup; check the files before continuing.

## Option B — DataLad fetch one annexed raw EEG file

```bash
datalad clone https://github.com/nemarDatasets/on006171 on006171
cd on006171
datalad get sub-01/eeg/sub-01_task-nocue_eeg.bdf
```

The dataset GitHub repository contains a pointer/symlink for the BDF; copying its short text contents from GitHub is **not** equivalent to obtaining real brain-wave data. DataLad resolves the annexed object.

## First integrity checks — before inference

1. Record the dataset version, BDF file bytes/checksum and exact event TSV SHA; make no silent replacements.
2. Confirm that the raw BioSemi BDF opens and that the sampling rate is approximately 1024 Hz, as stated in the public EEG JSON sidecar. Verify channel names, reference, eye channels, and signal units.
3. Reconcile the marker streams (`11/12/21/22`, `31/32`, and cue-specific codes), code 128 photodiode onset, `onset` seconds, and the BDF sample indices. **The public `sample` column contains non-integer text in some early records; do not assume it is a valid waveform index.**
4. Confirm that `subjective_r` 0/1 and raw response triggers 124/125 agree after time and trial matching; contact the dataset authors about missing derived labels first.
5. Only then extract strictly **pre-stimulus** electrical samples from development subjects. Prevent bidirectional filtering or any interpolation using poststimulus information.
6. Compare alpha power, sin/cos phase, and conventional history-based predictors with equal information, correct cue/contrast nuisance variables and participant-grouped cross-validation.
7. Do not turn a correlation with a verbal detection response into a claim about the causal origin of phenomenal experience.

## Minimal read-only opening test with MNE-Python

Once the file is actually downloaded (requires MNE installed):

```python
import mne
path = 'on006171/sub-01/eeg/sub-01_task-nocue_eeg.bdf'
raw = mne.io.read_raw_bdf(path, preload=False, verbose='ERROR')
print('Sampling frequency:', raw.info['sfreq'])
print('Number of channels:', len(raw.ch_names))
print('Samples:', raw.n_times)
```

This prints only recording metadata; it does **not** decode awareness, compute alpha phase, or establish any new result. Do not publish human-voltage predictions until event alignment and exclusion rules are independently checked.

**Official public source:** [NEMAR on006171 download guide](https://nemar.org/dataset/on006171) and [GitHub mirror](https://github.com/nemarDatasets/on006171).