# Minimal EEG acquisition checklist (for a network-connected machine)

The ChatGPT execution environment could query metadata but could **not** fetch EEG sample bytes from the public storage endpoint. These are commands to run on a research laptop or university workstation with internet access. They were not executed against the real remote EEG data here.

1. Install a supported Python environment and OpenNeuro downloader:

   `python -m pip install openneuro-py mne numpy scipy scikit-learn`

2. Download just the public **development participant sub-10** BrainVision triplet plus event labels (possibly ~1 GB, verify storage first). The downloader's documented `--include` option accepts multiple files:

```bash
openneuro-py download --dataset=ds005273 --target-dir=./ds005273 \
  --include=sub-10/eeg/sub-10_task-1_events.tsv \
  --include=sub-10/eeg/sub-10_task-1_eeg.vhdr \
  --include=sub-10/eeg/sub-10_task-1_eeg.vmrk \
  --include=sub-10/eeg/sub-10_task-1_eeg.eeg
```

The CLI may also accept `--source=nemar`, which uses the mirrored files and publishes checksums. The `.vhdr`, `.vmrk` and `.eeg` files must all be present and mutually consistent to read BrainVision.

3. Inspect raw files, channel names and event-label codebook **without modifying the outcome labels**. Do not use `value` as the literal stimulus code; decode the original `trial_type` strings with the study codebook.

4. Run the Phase 40 exploratory extractor on this **single development subject**. Its output is for QA only, not final model evaluation:

```bash
python phase40_extract_eeg.py --bids-root ./ds005273 --subjects sub-10 --out ./sub10_dev_epochs.npz
```

5. Once a sufficient number of development recordings are available and source synchronization is verified, the Phase 40 comparison can be run using a complete NPZ containing all predeclared dev/test subjects. Keep `sub-33..sub-42` untouched until models and exclusion rules are finalized.

**Note:** The paper refers to 1024 Hz in one methods passage, while NEMAR metadata report 1000 Hz. Verify each BrainVision header's actual sampling rate before analysis and update timing calculations by measured rather than assumed sample frequency if necessary. This would be a documented change to the frozen protocol.

Authoritative downloader documentation: https://github.com/openneuro-py/openneuro-py
Dataset: https://openneuro.org/datasets/ds005273