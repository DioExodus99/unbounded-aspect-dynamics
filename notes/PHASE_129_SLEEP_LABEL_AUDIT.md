# Phase 129 — What does the underlying sleep record say when a registry entry is negative?

When the combined registry reports no experience, how often did the originating file actually have a missing response?

Match cases one to one by the original Oudiette case ID. Check the two source archives by SHA-256 and extract band-power fractions from each EDF. Read original report labels separately from the registry.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Source EEG files processed in both studies | 554 | — | — |
| Oudiette cases reconciled | 246 | — | — |
| Explicit source zero codes | 7 | — | — |
| Registry negative labels | 18 | — | — |
| Missing source labels mapped to no experience in registry | 11 | — | — |
| Completeness of all extracted band features | 1 | — | — |

The discrepancy changes the count of usable negatives in a small class. Phases 122–128 omit this study; Phases 130–136 use the original labels for both EEG cohorts.

This audit applies to these releases. Other registry studies were not individually reconciled with source archives.

[Zhang and Wamsley recordings](https://doi.org/10.6084/m9.figshare.22226692.v1) · [Oudiette/Lacaux recordings](https://doi.org/10.6084/m9.figshare.22210684.v1) · [DREAM metadata v10](https://doi.org/10.26180/22133105.v10). Download the archives as `zhang.zip` and `oudiette.zip`. Run [the preparation script](../reproducibility/prepare_perspective_eeg.py) on that directory before the phase calculation. Only aggregate results are distributed here.

Run `python reproducibility/phase129_sleep_label_audit.py /path/to/data`. [Calculation](../reproducibility/phase129_sleep_label_audit.py) · [Full numerical result](../results/phase129_sleep_label_audit.json)
