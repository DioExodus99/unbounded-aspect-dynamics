# Reproduce Phases 10059–13058

From the repository root, using Python 3 with NumPy 2.3.5, SciPy 1.17.0, scikit-learn 1.8.0, openpyxl 3.1.5 and Matplotlib 3.10.8:

```sh
OPENBLAS_NUM_THREADS=1 python -B reproducibility/pump_series/run.py --out /tmp/uad-pump-series
OPENBLAS_NUM_THREADS=1 python -B reproducibility/pump_series/context_check.py --out /tmp/uad-pump-series
OPENBLAS_NUM_THREADS=1 python -B reproducibility/pump_series/verify.py --out /tmp/uad-pump-series
diff -ru results/pump_series /tmp/uad-pump-series
```

The main program downloads the source workbook and seven PDBs and checks the SHA-256 digests. For offline use, pass `--workbook file.xlsx` and `--pdb-dir DIR` to run.py, `--pdb-dir DIR` to context_check.py, and `--workbook file.xlsx` to verify.py. DIR contains uncompressed files named 6TK1.pdb through 6TK7.pdb. The endpoint times used for the two detailed runs are transcribed in the protocol and source table. They are distinct from their event angles in the workbook. The plot and equal-shift sensitivity calculation are outside the 3,000 numbered comparisons.

## Inputs and attribution

- Satoshi Yasuda, Masao Inoue, Kano Suzuki, Mitsunori Ikeguchi and Takeshi Murata. Supplementary Data 1, Fig. 5, Sup_Fig.2 and the run 5/35 detailed contact series. Workbook SHA-256 is `3d0b7e5e2765d768a89f3ba50303c6327ecb26b973c19b6c0c62a47835001de1`. [Study](https://doi.org/10.1038/s42003-026-11442-y) · [Workbook](https://static-content.springer.com/esm/art%3A10.1038%2Fs42003-026-11442-y/MediaObjects/42003_2026_11442_MOESM3_ESM.xlsx)
- Same authors, Supplementary Table 2, event and passage times. Supplementary PDF SHA-256 is `3f5c720007b1883954cd4c87af4f0a65c2ab5d7f91a726bbef43f72896d50fda`. [Supplementary information](https://static-content.springer.com/esm/art%3A10.1038%2Fs42003-026-11442-y/MediaObjects/42003_2026_11442_MOESM2_ESM.pdf)
- Petr Skopintsev and colleagues, time-resolved KR2 structure series; neutral dark 6TK6, acidic dark 6TK7, light models 6TK5 through 6TK1. Source-specific SHA-256 digests are in structures.py. [Study](https://doi.org/10.1038/s41586-020-2307-8) · [PDB entries linked under the primary citation](https://www.rcsb.org/structure/6TK5)

Each phase is a row in one of early.tsv, bins.tsv, tracks.tsv or structures.tsv. The compressed UTF-8 tab-separated file seven_questions.tsv.gz joins to them on phase and includes seven questions and seven answers per case. Scoring summaries and controls are separate files. The preceding phase’s workbook loader and contact-column definitions are reused. [Results report](../../notes/PUMP_SERIES_10059_13058.md) · [Analysis protocol](PROTOCOL.md)
