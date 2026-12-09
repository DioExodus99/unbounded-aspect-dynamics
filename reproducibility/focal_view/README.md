# Reproducing the 1,000 focal-view phases

Run from the repository root with Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, scikit-learn 1.8.0 and Matplotlib 3.10.8. The source event tables are public. Use a fresh dataset clone for the checkout command. It populates the 23 informative-cue event sheets in the development set at the pinned revision.

```bash
curl -fL https://raw.githubusercontent.com/TRI-AMDD/htp_md/4076e9baa8d2da0c9ee250bd2b75daa58d03986a/tests/test_data/nacl_water/traj.lammpstrj -o /tmp/uad-focal-coords.lammpstrj
git clone --no-checkout --filter=blob:none https://github.com/OpenNeuroDatasets/ds006171.git /tmp/uad-focal-bids
export OPENBLAS_NUM_THREADS=1
python -B reproducibility/focal_view/run.py /tmp/uad-focal-coords.lammpstrj /tmp/uad-focal-bids /tmp/uad-focal --checkout
python -B reproducibility/focal_view/verify.py /tmp/uad-focal-coords.lammpstrj /tmp/uad-focal-bids /tmp/uad-focal
python -B reproducibility/focal_view/plot.py /tmp/uad-focal-coords.lammpstrj /tmp/uad-focal
(cd /tmp/uad-focal && sha256sum -c -) < results/focal_view/SHA256SUMS
```

The molecular parser checks the source trajectory's SHA-256. The human reader verifies each event sheet against the Git blob at revision 6e95574c171bed376b9e1c0c1507a7bd556a787c. The output manifest covers all ten generated forecast, diagnostic and question tables. The separate plot uses a recorded partner exchange and includes its six plotted rows in illustrated_case.tsv. The verifier rebuilds contact outcomes from the periodic coordinates with an independent neighbor-search implementation, checks human outcomes against the event tables, audits matching and recomputes primary scores from the exported probabilities.

| File | Contents |
|---|---|
| phases.tsv | One row per primary forecast. Branch-specific fields are blank where inapplicable. The y column is contact with the named chloride or an explicit seen report. |
| scores.tsv, paired_intervals.tsv | Model comparisons, eligible sample sizes, positive counts and conditional intervals. |
| contact_counts.tsv, geometry.tsv | Partner-specific versus any-partner encounters, training coverage and invariance checks. |
| report_coverage.tsv, public_inputs.tsv | Coverage, response verification and source hashes for the event files. |
| match_summary.tsv, matched_stimuli.tsv | Exact and approximate within-person matches and both trials of each matched pair. |
| questions.tsv.gz | Eight perspective questions and answers per primary forecast. |

[Protocol committed before scoring](PROTOCOL.md) · [Amendment committed before the human scores](CONTRAST_AMENDMENT.md) · [Report](../../notes/FOCAL_VIEW_18168_19167.md) · [Task contrast generation](https://github.com/necog-UAM/PrestimAlphaPhase/blob/bc363da9a495670f627322f13a5a1a1ef6ce1363/task/aleatorization_alpha.m#L285-L299) · [Task response coding](https://github.com/necog-UAM/PrestimAlphaPhase/blob/bc363da9a495670f627322f13a5a1a1ef6ce1363/task/informativetask.m#L766-L778)
