# Reproduce Phase 19171

Run in a clone with Git history containing revision be0e59a5ca4c3ba1a18ffc41ab533a370ee27ec6. Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0 were used. The optional figure uses Matplotlib 3.10.8. The first run downloads four public tables to a cache and verifies their SHA-256. Existing cached files are verified on every run. The prior ion trajectory is decoded from its published lossless archive. The inventory reads original Git objects, including binary files.

```sh
export OPENBLAS_NUM_THREADS=1
cache=$(mktemp -d)
output=$(mktemp -d)
python -B reproducibility/question_codes/run.py "$cache" "$output"
(cd "$output" && sha256sum -c -) < results/question_codes/SHA256SUMS
python -B reproducibility/question_codes/figure.py "$output/three_angles.png"
cmp "$output/three_angles.png" results/question_codes/three_angles.png
```

The primary processed record IDs correspond to published phase numbers, R row numbers, ABC piece identifiers, the one-based order of the scikit-learn diagnostic CSV, or public project paths. All scientific data are descriptive. The receiver reconstructs reported quantities and labels at specified tolerances. No model for clinical use or conscious awareness is fitted. Primary decoder centers are admissible reconstructions in the specified numeric tolerance. Their location can extend beyond the observed sample range.

## Input sources

- Molecular sodium and human visual reports reuse the development subsets and the definitions in the preceding work. [Focal-view report](../../notes/FOCAL_VIEW_18168_19167.md) · [NaCl source](https://github.com/TRI-AMDD/htp_md/tree/4076e9baa8d2da0c9ee250bd2b75daa58d03986a/tests/test_data/nacl_water) · [Melcón et al.](https://doi.org/10.1111/psyp.14525)
- Agricultural data use dry plant weight and treatment from the R datasets package. Textile engineering uses breaks per loom and wool type. The pinned CSV mirror and SHA-256 values are in records.py. [Plant growth, source documentation](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/PlantGrowth.html) · [Warp breaks, source documentation](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/warpbreaks.html) · [Rdatasets snapshot](https://github.com/vincentarelbundock/Rdatasets/tree/1dcc2bf5f955cc1224a3e1307256e1fe86b68dae)
- Music uses movement measure counts and annotated key from the Annotated Beethoven Corpus by Neuwirth, Harasim, Moss and Rohrmeier. We use the source's last_mc column, before expanding repeats. [Corpus paper](https://doi.org/10.3389/fdigh.2018.00016) · [Pinned metadata](https://github.com/DCMLab/ABC/blob/b6b7d38500bacb30c81db7e09d8790df1a2edd46/metadata.tsv)
- Health research uses the released Wisconsin Diagnostic Breast Cancer measurements by Wolberg, Street and Mangasarian and collaborators. The case order and labels are from the scikit-learn 1.8.0 data file. [UCI data and citation](https://archive.ics.uci.edu/dataset/17/breast+cancer+wisconsin+diagnostic) · [Pinned CSV](https://github.com/scikit-learn/scikit-learn/blob/1.8.0/sklearn/datasets/data/breast_cancer.csv)

[Pre-analysis protocol](PROTOCOL.md) · [Results](../../notes/QUESTION_CODES_19171.md) · [Theory](../../notes/QUESTION_CODES_THEORY.md) · [Equal-cap derivation](../../notes/QUESTION_CODES_SPHERE.md)
