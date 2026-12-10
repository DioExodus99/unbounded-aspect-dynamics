# Reproduce UAD phases 80,205–85,204

Run from the repository root with Python 3, NumPy and SciPy. The first command retrieves the authors' archive and checks its SHA-256 and that of the cleaned CSV. Supply an existing copy with the same digest to work offline. Only aggregate human outputs are published here. [Original archive](https://osf.io/download/ueahw/) · [Study report](../../results/assistant_comparison/source_origins/README.md)

```sh
python -B reproducibility/source_origins/human.py --archive /tmp/uad-origins.zip --fetch
python -B reproducibility/source_origins/verify.py /tmp/uad-origins.zip
OPENBLAS_NUM_THREADS=1 python -B reproducibility/source_origins/adjustment.py --archive /tmp/uad-origins.zip
python -B reproducibility/source_origins/probe.py
python -B reproducibility/source_origins/human.py --phase 80285
```

The grid crosses five claim families (including pooled), five starting-belief bands (including pooled), five thresholds, four panels, two directions and five questions. For each phase the data include the counts of contributing people (nodes 1, 2, 4 and 5) or claims (node 3). Node 2's columns give fractions favoring independent and shared sources, respectively. Node 4 compares pooled and source-aware Brier loss in that order. Node 5 uses rating points per exposure. For the other nodes, fractions are on the 0–1 scale. A blank numeric cell denotes an unavailable estimate.

**Independent replay.** The primary analysis vectorizes over the authors' oriented ratings and cross-checks their sign against the originals. The replay independently reads pre/post ratings and the raw stance, counts successes and movements by hand-coded groups, uses exact integer cross-products to count ties, and evaluates the two squared errors for success and failure explicitly. It checks each result, support count, omitted-block refit, parent ID and question uniqueness, plus the inverse spherical chart and norm on the stored coordinates. The case-mix check compares a full least-squares fit with repeated group demeaning. [Replay results](../../results/assistant_comparison/source_origins/verification.json) · [Adjusted estimate](../../results/assistant_comparison/source_origins/adjustment.json)

**Order of work.** The source study's overall direction was publicly known. The main reanalysis and response rules were frozen before scoring, and the answers to the shuffled source-history questions were committed before unmasking. The two additional sensitivity analyses were specified after the main human result and before their respective calculations. These are auditable within-project decisions. [Main design](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/6c3e1c7bdafa4517b98cfdd997e315d8c4b10792) · [Session answers](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/af4f7c6f94b9442b00732fc6c632b881ad88be91) · [Dependence check](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/e07f9a786f456de2069c8373711aa3d2b3d68bc6) · [Adjustment check](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/b73c25fe084d9f4c4e99b5215864fe4a41576554)

**Source model.** The probe checks the shuffle against a seed commitment and regenerates both question and key files. It enumerates the joint correctness table under each true token side, then separately checks choices from the odds product. For a pair with marginal accuracy `a`, joint correct probability `t`, and third-witness accuracy `b`, the probability of the twice-endorsed side is `t(1−b) / [t(1−b) + (1−2a+t)b]`. The bounds are attainable by the explicit four cells in the script. The third witness remains conditionally independent throughout. The copy mixture sets `t=(1−c)a²+ca`, where `c` is the prior copy probability. This mixes likelihoods before normalization.

From the Lean project directory use the pinned mathlib and Lean 4.19.0 to replay the algebra. Four checked results cover the table, the copy threshold, the joint-error threshold and the cross-multiplied posterior difference. The probability interpretation requires the model assumptions. [Lean source](OriginBounds.lean)

```sh
cd reproducibility/lean
lake exe cache get
lake build UADSphericalDNE
lake env lean ../source_origins/OriginBounds.lean
```
