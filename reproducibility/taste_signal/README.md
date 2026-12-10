# Replay the paired tasting analysis

Jiang and Sakai (2026) collected the recordings and ratings. The UAD models, held-out tests, transfer analysis and interpretations are secondary analyses. The authors' original data are available under their OSF usage statement. The commands below download the public processed tables into local folders and verify their SHA-256 hashes. No per-person records or predictions are included in this release. [Data and usage statement](https://doi.org/10.17605/OSF.IO/USY8X) · [Paper](https://doi.org/10.3390/foods15213916)

The numerical analysis ran on CPython 3.12.16, NumPy 2.3.5, pandas 2.2.3 and SciPy 1.17.0. Matplotlib is only needed to regenerate the figure. From the repository root, run these commands in a Python environment with the listed packages.

```sh
python reproducibility/taste_signal/data.py /tmp/uad-packaging
python reproducibility/taste_signal/analyze.py /tmp/uad-packaging /tmp/uad-tasting-results
python reproducibility/taste_signal/verify.py /tmp/uad-packaging /tmp/uad-tasting-results
python reproducibility/taste_signal/transfer.py /tmp/uad-packaging /tmp/uad-odor /tmp/uad-tasting-results/transfer.json
python reproducibility/taste_signal/figure.py /tmp/uad-tasting-results
python reproducibility/taste_signal/phase.py 41183
```

The last command reads the published score file and prints all eight project questions and the four checks for that phase. Phase 36,173 is the first, and 46,172 the last. For a browser-readable summary of each phase use the 20 tab-separated pages. [Browse](../../results/taste_signal/README.md)

The numbered protocol was frozen in commit [7165328](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/7165328abd695dcdd6d58e4d3090a4d70d28cfcb). The exploratory transfer test was designed after the packaging scores and frozen separately in [b001fb0](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/b001fb0a44df51e87499a74f242d953f77c89026). Its results are outside the numbered grid. Pinned source file locations and hashes are in [the packaging manifest](sources.json) and [the odor manifest](transfer_sources.json).

The independent check rebuilds the primary losses from the standalone behavioral file and the two hemoglobin files, using the authors' joined condition crosswalk and a stacked least-squares solver. It verifies phase coverage, public browse pages, arithmetic and signs. All grouping, transformations and signal scales exclude that fold’s test people. The across-channel summary requires half the instrument’s measurement channels, and the grid's native columns and spatial differences use complete three-cue profiles. The four-check scores share training participants across folds. Session-wide published preprocessing and unmeasured physiology limit temporal and biological interpretation. [Two new Lean identities](../lean/README.md)
