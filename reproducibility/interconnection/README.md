# Reproduce phases 3455–3954

[Research report](../../notes/INTERCONNECTED_PERSPECTIVES_3455_3954.md) · [Initial protocol](PROTOCOL.md) · [Standard and spherical comparison amendment](COMPARISON.md) · [500 phase records](../../results/interconnection/phase_manifest.tsv)

From the UAD repository root, obtain the original four MATLAB files from Bang et al.'s publicly released, anonymized experiment 6. The runner checks their SHA-256 digests before computing any human outcomes. The source authors retain authorship of those observations. The release contains newly derived dyad and simulation measurements. [Study and task details](https://doi.org/10.1038/s41562-017-0117) · [Source repository and license](https://github.com/danbang/article-confidence-matching/tree/1a4ce162affcdc3f9842aa90a88dfad5f88baaaf)

```sh
git clone https://github.com/danbang/article-confidence-matching ../shared-human
git -C ../shared-human checkout 1a4ce162affcdc3f9842aa90a88dfad5f88baaaf
python reproducibility/interconnection/verify.py results/interconnection notes/interconnection ../shared-human
python reproducibility/interconnection/run.py ../shared-human ../shared-rebuild/results ../shared-rebuild/notes
diff -qr results/interconnection ../shared-rebuild/results
diff -qr notes/interconnection ../shared-rebuild/notes
```

The release used Python 3.12.16, SciPy 1.17.0, NumPy 2.3.5, pandas 2.2.3 and Matplotlib 3.10.8. Source data and fixed SHA-256-derived world seeds make the runs reproducible. Software, rendering and font versions can change the last numerical digits or image bytes. The reference rerun used the release environment.

## Outputs

| File | What to read |
|---|---|
| human_pairs.tsv | One row per 160-trial dyad session. Angles are degrees, mean gaps are confidence-scale points, total variation and Euclidean distance use raw category probabilities. Delta subtracts the isolated baseline. Team accuracy is defined only in the social task. |
| human_blocks.tsv | The same summaries for four consecutive 40-trial blocks. Blocks 2–4 also carry their forward forecast scores. NA marks unavailable quantities. |
| forward_forecasts.tsv | At each cutoff, both six-class probability vectors and their mean multicategory Brier scores on the next 80 person-ratings. Train ratings count both partners. |
| wiring.tsv | One row per seed/common-input/wiring/width cell, containing all four bit-pair counts (65,536 bits per row), directed effects and geometry. Angles use degrees, fractions range from zero to one. Dependence compares the joint distribution with the product of observed marginals. |
| phase_records.jsonl | Canonical ascending numeric record for every phase, including all exact observational and do-intervention tables in phases 3935–3950. Cell order is 00, 01, 10, 11. For each mechanism the three tables are observational, set A=0 and set A=1. |
| phase_manifest.tsv, summary.json, shared_input_and_influence.png | Links to each phase, full primary averages and classifier counts, and the plotted measurements. |
| SHA256SUMS | SHA-256 for all seven other data tables/summary records plus the figure. From the results directory, run `sha256sum -c SHA256SUMS`. The Git commit also identifies code and narrative pages. |

The independent verifier constructs simulations with explicit NumPy bit arrays, enumerates within-stimulus cross-person choice pairings, recomputes the square-root distances from chord lengths, expands the normalized squared chord formula and scores the held-forward ratings with a separate Brier identity. It recounts all 96 blocks, 24 dyad summaries, 72 forward comparisons and 25,165,824 bit pairs. It verifies the closed-form probability tables, phase links, record checksums and classification counts. One phase denotes one defined unit of this experimental design. The 500 rows share observations and do not constitute 500 independent studies.
