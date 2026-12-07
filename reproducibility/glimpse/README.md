# Reproducing the glimpse comparisons

The prerecording [protocol](PROTOCOL.md) specifies the cohorts, EEG windows and assistant scoring rules. The [synthesis](../../notes/GLIMPSE_653_952.md) links the phase files and describes the limitations. Code was run with Python 3.11+, NumPy 2.3.5, pandas 2.2.3, Pillow 13.0.0 and Matplotlib 3.10.8. Use the recorded Pillow version to reproduce the stimulus-sheet byte hashes, which include the font rasterization.

## Sources

- For the masked-word study, obtain the [retained-participant CSV](https://osf.io/download/n68vu/) and [trial archive](https://osf.io/download/3uxhz/). Keep the filenames **KieferKammer_ObjectiveSubjectiveAwareness.csv** and **KieferKammer_ObjectiveSubjectiveAwareness_raw_data.zip**. The repository’s [raw-data reader](../perspective_mask.py) checks both hashes.
- For the grating experiment, use the [Phase 352 input URLs, names and SHA-256 hashes](../phase352_sources.tsv) and its [download example](../../notes/PHASE_352_BEHAVIOR_EEG_ALIGNMENT.md). The reader verifies these source snapshots and matches complete experimental blocks using the physical stimulus sequence and the two timing logs. It excludes trials flagged as task errors and checks tilt correctness against the recorded response and correct key. Participants 10–30, excluding identifier 17, are the first 20 development records. EEG pilot identifiers are 10–14.
- The [epoch manifest](epoch_manifest.tsv) identifies each uncompressed EEG byte range, the recording object’s ETag, the onset sample and a SHA-256 for the retrieved range. The downloader reads only these windows from the public [OpenNeuro source](https://openneuro.org/datasets/ds005273/versions/1.0.0). No acquisition of new human measurements is involved.
- The assistant stimuli are generated in this repository. [Frozen responses](../../results/glimpse/frozen_responses.tsv) and [six display hashes](../../results/glimpse/stimulus_hashes.tsv) identify the particular run. Input generation and deterministic scoring can be reproduced. A second assistant run may produce different choices.

## Run

From the repository root, point the first two inputs to the corresponding downloaded study files and use empty directories for downloaded epochs and reproduced output.

```sh
python reproducibility/glimpse/epochs.py /path/to/grating-files /path/to/epochs /path/to/new_epoch_manifest.tsv
cmp /path/to/new_epoch_manifest.tsv reproducibility/glimpse/epoch_manifest.tsv
python reproducibility/glimpse/run.py /path/to/word-files /path/to/grating-files /path/to/epochs /path/to/output
python reproducibility/glimpse/figure.py /path/to/output/results/glimpse
```

The main runner regenerates all six display sheets in a temporary directory and validates their hashes. It reads every epoch with its expected hash, reselects all 100 trial pairs and checks their onset samples. For a standalone copy of the display sheets and answer key, run `python reproducibility/glimpse/stimuli.py /path/to/sheets`. Each phase publishes aggregate measurements across its retained pairs. The public source contains the original waveforms.

## Measurements

DNE and signed differences use fractions for behavior, µV for voltage, and Pearson correlation coefficients for the within-window signals. The direct pair in each file binds the two named readings. Only comparable measurements are averaged. A mean positive coordinate is a geometric mean after encoding. EEG is read at 1 kHz in multiplexed, little-endian float32 format with 63 channels. Values are multiplied by the channel-specific µV scale from the recorded header. Window endpoints on the right are excluded.

For each selected participant five posterior/frontal/eye regional definitions are used in the code (left posterior O1/PO3/PO7, right posterior O2/PO4/PO8, combined posterior mean, frontal F3/Fz/F4, and eyes EOG1 minus EOG2). The paired amplitude screen uses the 11 constituent channels over the full −200 to +500 ms epoch. The main calculation retains the acquisition reference, baselines the signal and applies no further filtering or source reconstruction. RMS is computed from the baseline-corrected eye-channel difference. The reference-sensitivity calculation was added after observing the regional results. It uses the same pairs and windows.

The human summary file gives the number eligible for a paired estimate and the planned count. Missing individual readings are blank in the data. A group mean uses only people with both readings available. Intervals are paired, percentile observer bootstraps with a fixed seed and no multiplicity adjustment. Repeated windows or tasks do not add independent participants. The image-control filter matches the known frequency, orientation and envelope with both sine and cosine phases. It scores the enlarged display’s source pixels and chooses the side/tilt combination with the highest magnitude. Chance matches at amplitude zero have no signal correspondence.
