# Replay the 5,000 directional taste forecasts

From the repository root, use the [version 1 workbook and environment](../taste_repeats/README.md). The scorer verifies the workbook SHA-256 and the equality of the repeated programs across the five delivered compounds and 30 seconds. The published tables contain aggregate results. Participants and folds follow the source conventions of the earlier phases.

```sh
python -B reproducibility/taste_direction/score.py /path/to/data.xlsx /tmp/taste-direction
python -B reproducibility/taste_direction/audit.py /path/to/data.xlsx /tmp/taste-direction
python -B reproducibility/taste_direction/phase.py 50257
python -B reproducibility/taste_direction/phase.py 50213 --directory /tmp/taste-direction
```

To regenerate the report figure, run `python -B reproducibility/taste_direction/figure.py /tmp/taste-direction` with Matplotlib installed.

The last two commands in the block open the S02 primary and reverse directions. For each ID the phase reader uses the published values to give the question, prerequisite, eight perspectives, four checks, result and decision rule. Data columns include both losses for each prediction comparison, four held-out fold gains, all four joint counts and the phase ID reached by reversing the roles. The published TSVs keep 12 significant digits. Summary JSON and internal calculations use full precision.

The audit independently reads the relevant workbook cells, uses training-cell masks to reconstruct every held-out prediction, explicitly enumerates every different-person pairing and checks every reverse link, sphere inverse, primary estimate and refitted interval. Each estimate pools equally across the four recipes within participant. Spherical coordinates use (2a/d, 2b/d, (d−2)/d), where d = 1 + a² + b² and a and b are the two marginal selection rates. Ordinary joint counts are given alongside the coordinates.

[Protocol fixed before scoring](PROTOCOL.md) · [Research report and all phase records](../../results/taste_branches/direction/README.md)
