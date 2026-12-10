# Replay the changed-card and observer study

From the repository root, use Python with Pillow 13.0.0 for identical board rendering. The grid uses NumPy and imports the project's existing spherical chart from taste_repeats, which also imports SciPy and pandas. The independent verifier uses the Python standard library. The visual replay scores the already recorded session answers. Collecting responses from another model would be a new experiment.

```sh
python -B reproducibility/report_replay/visual.py
python -B reproducibility/report_replay/grid.py
python -B reproducibility/report_replay/verify.py
python -B reproducibility/report_replay/grid.py --phase 67760
```

The visual replay checks the seed commitment and byte-compares both boards and the key, reads the recorded answers and scores its pixel rule on the published images. The main grid sums the joint law of the two inputs and two reports, then integrates each observer's optimal decisions. The independent verifier enumerates underlying errors and flips with integer weights, implements the decision scores separately, and checks the saved components, 20,000 sensitivity results, spherical coordinates and analytic full-view formulas. The largest numerical or serialization discrepancy was below two trillionths.

To verify the Lean module, use the pinned environment and build instructions in [reproducibility/lean](../lean/README.md). From that directory run:

```sh
lake env lean ../report_replay/Replay.lean
```

The checked declarations establish that identical observable finite distributions limit source classification to chance at equal priors and prove how the two model formulas respond to the switch rate. The independent enumeration checks the derivation of those formulas on the finite grid. These proofs address observability under stated assumptions.

[Protocol fixed before collection](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/0dc2c7acaccd5b9e3ebb201bfb15747670661e46) · [First answers fixed before viewing round B](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/939db0ea87d354fb0a435533fb18e2ecc1340d6c) · [Second answers fixed before scoring](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/7a7ac8ca164d849d2c89becb16eef65a7e5a6d36) · [Report](../../results/assistant_comparison/report_replay/README.md)
