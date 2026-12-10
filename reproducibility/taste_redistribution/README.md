# Reproduce the fixed-total taste comparisons

Download data.xlsx from version 1 of the [Visalli and Béno dataset](https://data.mendeley.com/datasets/3j6h7mrxnf/1). Expected SHA-256 is `446e267f41bbd794556db39026d3776c5757144ebbe6604e58a04d69b9bf9fe3`. The scripts use Python 3.12, NumPy, pandas, SciPy and openpyxl. Work from the repository root.

```sh
python -B reproducibility/taste_redistribution/score.py /path/to/data.xlsx /tmp/uad-redistribution
python -B reproducibility/taste_redistribution/unusual.py /path/to/data.xlsx /tmp/uad-redistribution
python -B reproducibility/taste_redistribution/verify.py /path/to/data.xlsx /tmp/uad-redistribution
python -B reproducibility/taste_redistribution/phase.py 64705 --directory /tmp/uad-redistribution
```

The independent verifier reads the physical workbook rows, uses the raw event reconstruction from the previous batch, enumerates every different-person comparison and derives prediction losses from counts of 0/1 outcomes in held-out folds. For the salt-and-mint check it rebuilds label-specific intervals from the original workbook. It verifies the reader's recipe assignments and ties against a separate implementation. Running the scorer and verifier twice reproduced all 20 phase tables and both JSON files byte for byte. Signed zero in machine arithmetic is treated as zero.

For the direct UAD chart let d=1+a²+b² and write (2a/d,2b/d,(d−2)/d). Each defined row checks unit length and reconstructs the native pair as (x/(1−z),y/(1−z)). The missing-cell result is a separate mathematical statement. Use the installed toolchain and Mathlib environment from the repository's [Lean setup](../lean/README.md). From reproducibility/lean after building the chart, run:

```sh
lake env lean ../taste_redistribution/CrossedSchedules.lean
```

The three theorems cover the bounds, attainment at the endpoints, and every intermediate value. They use the standard Lean foundations reported by the axiom audit. They establish no empirical or causal mechanism.

The protocol was fixed before computing each corresponding result. [Main grid](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/7ceb6a488a00ffaceabaa8623101b7198e96b557) · [Missing cells](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/490d9bfb1ac783f8c845296a626932fa4faed436) · [Unusual combinations](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/d318fc350d38c9cc108b8a4ee6bbc0f7bd315967) · [Reverse reader](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/a88dcd146c7ac43a5c079f396d17ace9ad9b1b72) · [Research report](../../results/taste_branches/redistribution/README.md)
