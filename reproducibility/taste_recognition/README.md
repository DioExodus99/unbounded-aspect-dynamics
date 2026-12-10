# Replay the recognition-to-mixture analyses

The analysis plan, including the primary comparison and companion endpoint, was published in [commit 44ee87a8](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/44ee87a8e8f0b2e5623db0d3ad63b280155d2b60) before calculating the results. This is an exploratory reanalysis of previously inspected archives. The scoring and verification scripts use only the two attributed source workbooks and the repository code. [Protocol](PROTOCOL.md) · [Results and phase index](../../results/taste_branches/recognition/README.md)

Download version 1 of both workbooks. Keep the originals intact. Both have attribution licenses (CC BY 4.0).

| Input | Source | Expected SHA-256 |
| --- | --- | --- |
| Visalli and Béno, data.xlsx | [Mendeley Data](https://data.mendeley.com/datasets/3j6h7mrxnf/1) | `446e267f41bbd794556db39026d3776c5757144ebbe6604e58a04d69b9bf9fe3` |
| Lu-Lu Zhang, Rawdata.xlsx | [Mendeley Data](https://data.mendeley.com/datasets/b8w4vwgdnn/1) | `1e86a4674524f4b67ad18dc223a9d2391b60202806546279dcc7e72d6a3130d5` |

Run from the repository root with Python 3.12, NumPy, SciPy, pandas, openpyxl and Matplotlib. Use a new output directory for the replay.

```sh
python -B reproducibility/taste_recognition/score.py /path/to/data.xlsx /tmp/taste-recognition
python -B reproducibility/taste_recognition/companion.py /path/to/Rawdata.xlsx /tmp/taste-recognition
python -B reproducibility/taste_recognition/verify.py /path/to/data.xlsx /path/to/Rawdata.xlsx /tmp/taste-recognition
python -B reproducibility/taste_recognition/figure.py /tmp/taste-recognition
python -B reproducibility/taste_recognition/phase.py 55207 --directory /tmp/taste-recognition
```

The independent verifier reconstructs simple-stimulus flags and physical programs from source rows, integrates live selections until STOP, rebuilds retrospective selections, and recalculates every contrast and held-out forecast. It checks all 5,000 pooled results, 20,000 fold slots and 4,800 defined sphere inverses, including the signs of the original components. It also recomputes the main and sensitivity intervals, and verifies the second workbook with an independent adjacent-dose tally and bootstrap. No phase reuses a held-out person's mixture reports to fit that person's prediction. Participants' simple naming outcomes are covariates available by design. The 14 original recipes recur in train and test.

For each supported phase the direct spherical chart stores the two ordinary means in the same row. The map and inverse also hold for signed components such as each recognition group's present-minus-absent rate. The existing [Lean proofs](../lean/UADSphericalDNE.lean) cover the squared norm and exact inverse for all real inputs. Run [the Lean audit](../lean/README.md) to check them. The proofs concern the representation and do not establish a relationship between physical stimulation and subjective experience.
