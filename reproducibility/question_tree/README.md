# Reproduce phases 23173–26172

Joe's question tree uses Who, What, Where, Why, When, How, If and Can for every primary question. Each phase has four checks, a conclusion, its earlier source, its parent and any registered children. [Eight-perspective convention](PERSPECTIVES.md) · [Frozen protocol](PROTOCOL.md) · [3,000 question specifications](registered.tsv.gz) · [Browse results](../../results/question_tree/README.md)

## Replay from the published records

Use Python 3.12 and NumPy. The score and verification commands run offline. A single-phase command computes its five-node tree to reproduce the selection decisions and prints the requested phase.

```sh
python -B reproducibility/question_tree/run.py --phase 23473
python -B reproducibility/question_tree/run.py --phase 23176
python -B reproducibility/question_tree/run.py --output /tmp/uad-question-tree-replay
python -B reproducibility/question_tree/verify.py --output /tmp/uad-question-tree-replay
diff -rq results/question_tree /tmp/uad-question-tree-replay
```

The main calculation fits bin probabilities and scores predictions case by case. For the 599 archived trees the verifier independently builds counts by group, fold, all five clue bits and outcome. It recomputes the calibration choices, branch decisions, losses, support rules and perturbation bounds. For the special tree it computes the mixing expectation as an exact rational quantity and independently scores the four comparisons in each node. The verifier also checks all parent links, records, scores, decision codes, perspective answers, browse-page contents and output checksums.

## Rebuild the water observations from coordinates

We used the sodium and potassium runs deposited by Yury Trofimov, Anton Chugunov and Alexander Vassilevski. The derived case table and analysis are new to this release. Use the earlier acquisition tool for the exact coordinate prefixes. The extraction code checks all four source hashes and verifies the 50 ps interval and orthorhombic periodic boxes. Atom identity is the one-based topology index. Sodium and potassium are fitted and scored separately where specified. The source coordinate dataset is distributed under CC BY 4.0. [Original data and attribution](https://zenodo.org/records/14979942) · [Acquisition and content hashes](../channel_exit/README.md)

Use MDTraj 1.11.2, SciPy and NumPy for the following commands. For inputs already acquired, skip the first command. The second extracts both species with a spatial index. The third independently scans all water oxygens and verifies all 11,253 reduced records byte for byte after decompression.

```sh
python -B reproducibility/channel_exit/acquire.py /tmp/uad-navms
python -B reproducibility/question_tree/water_coordinates.py /tmp/uad-navms /tmp/uad-water-records.tsv.gz
python -B reproducibility/question_tree/water_coordinates.py /tmp/uad-navms /tmp/uad-water-records.tsv.gz --verify-direct
python -B reproducibility/question_tree/run.py --water /tmp/uad-water-records.tsv.gz --output /tmp/uad-question-tree-from-xtc
python -B reproducibility/question_tree/verify.py --output /tmp/uad-question-tree-from-xtc
```

The water table includes the species, frame-pair index, later frame, ion and chloride IDs, both full-shell counts, shared full-shell count, both directional-cone counts, shared cone count and replacement count. It stores reduced counts. Follow the acquisition links for the underlying per-water coordinates and identities. Deterministic gzip timestamps are used throughout. Compression bytes can differ between zlib versions.

## Following a branch

Start with a question at one of the 600 roots. Read the Who through Can rows beneath its numerical results. In an ordinary tree, “How” names the third clue selected on calibration. Rule present and rule absent are both examined, and the next measurement can differ between them. In a leaf, “How” identifies the old and new clue and whether the fourth measurement was added or substituted. “If” gives the actual result of a specified sensitivity check. “Can” gives the compound verdict and the next phase or terminal status. The separate tables provide machine-readable versions of the same relationships. [Perspective answers](../../results/question_tree/perspectives.tsv.gz) · [All routes and conclusions](../../results/question_tree/series.tsv.gz)

When a bin has $h$ successes among $n$ fitted cases, use $p=(h+0.5)/(n+1)$. For a model with bin estimate $p$ and branch frequency $q$, the ordinary pooled estimate is $(p+q)/2$. The spherical pooled estimate is $\sin^2[(\arcsin\sqrt p+\arcsin\sqrt q)/2]$. Evaluate on exactly the same destination cases. The archived root's angular loss scores the squared angular distance between the forecast and the observed endpoint. The four ordered decisions for each numbered phase also have an ordinary ternary code and a reversible unit-sphere representation, following the previous release. [Decision-code definition and inverse](../question_series/README.md#the-ordinary-and-spherical-decision-codes)
