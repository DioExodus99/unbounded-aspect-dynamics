# Reproduce phases 55,201–55,204

The scoring rules were published before these outcome calculations. The prior exploratory analyses and the workbook layout were already known. [Frozen protocol commit](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/21ea445dfa828668b6106c3e6ab584f85a5992a3) · [Full protocol](PROTOCOL.md)

## Inputs

- Download the original Excel workbook for version 1 of the Zhang dataset. The script checks SHA-256 `1e86a4674524f4b67ad18dc223a9d2391b60202806546279dcc7e72d6a3130d5` and the four series and eight dose labels. [Download page and attribution](https://doi.org/10.17632/b8w4vwgdnn.1)
- Use the four archived sodium chloride simulations included in this repository. The script checks the published file hashes before scoring. [Trajectory directory](../../results/bridge_water/trajectories) · [Checksums](../bridge_water/trajectories.sha256)

## Run from the repository root

The recorded environment used Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, pandas 2.2.3, openpyxl 3.1.5 and MDTraj 1.11.0. The second argument is an output directory. Set it to a fresh location to compare the results with the published JSON.

```sh
python -B reproducibility/repeats_and_shells/score.py /path/to/Rawdata.xlsx /tmp/uad-repeats-shells
python -B reproducibility/repeats_and_shells/verify.py /path/to/Rawdata.xlsx /tmp/uad-repeats-shells
diff results/taste_branches/reference_ratings/scores.json /tmp/uad-repeats-shells/results/taste_branches/reference_ratings/scores.json
diff results/bridge_water/shell_identity/scores.json /tmp/uad-repeats-shells/results/bridge_water/shell_identity/scores.json
```

The verifier reads workbook rows separately, reconstructs oxygen-ID sets directly from the XTC trajectories and checks each band, seed and pooled result. It checks the paired confidence intervals and all 20 inverse projections. Each phase has four related checks (dose bands or simulation seeds), plus a pooled summary.

The conventional outputs are squared errors, counts and fractions. For a pair of values `a, b`, the direct spherical chart sets `d = 1 + a² + b²` and stores `(2a/d, 2b/d, (d−2)/d)`. Recover `a = x/(1−z)` and `b = y/(1−z)`. The chart preserves the two selected values. Calculating them still requires the original ratings or molecular identities.

[Sensory findings](../../results/taste_branches/reference_ratings/README.md) · [Molecular findings](../../results/bridge_water/shell_identity/README.md)
