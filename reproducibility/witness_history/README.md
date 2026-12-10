# Reproduce the witness-history study

The session responded in order Mira then Teo by reading the published stories. Its fixed responses can be rescored locally. Python 3.12 and NumPy were used. The primary grid reuses the repository's existing spherical chart in taste_repeats, which imports SciPy and spreadsheet-reading dependencies. From the repository root:

```sh
python -B reproducibility/witness_history/session.py
python -B reproducibility/witness_history/grid.py
python -B reproducibility/witness_history/verify.py
python -B reproducibility/witness_history/two_questions.py
python -B reproducibility/witness_history/grid.py --phase 72704
```

The first script regenerates and checks both the story file and matching key, then scores the saved answers and four rules. The main grid uses integer weights on 128 possible histories at each setting. It pools them by observed record, asks all four possible questions within each record, and computes five endpoints. The second implementation reconstructs histories from three actual token locations and witness event lists, creates an integer contingency table, and computes decision errors separately. It checked all five scores, four conditioned movement patterns per phase, 1,000 query-choice distributions and the direct spherical chart. The greatest discrepancy, including released numeric rounding, was below two trillionths. The two-question follow-up checks conditional independence by integer equality.

For the Lean statements use the project's [pinned Lean 4.19 environment](../lean/README.md). From that environment's directory run:

```sh
lake env lean ../witness_history/WitnessBounds.lean
```

Lean checked the fair-twin identity, the mixture upper bound and the one- and two-query claims for the explicit four-history case. The last Boolean identity uses no axioms. The real-valued statements use standard mathlib foundations listed by the audit. These are statements about specified observations and rules.

[Protocol committed before answers](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/1177d879d686d3620241a93f329cac31156b11f4) · [Responses committed before scoring](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/52eb871e9277561f29df87d8fdf339855dbe10be) · [Two-question follow-up fixed after the main grid](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/59ba2b54f07112ecb270298c2a74ebe2206ce1ff) · [Study results](../../results/assistant_comparison/witness_history/README.md)
