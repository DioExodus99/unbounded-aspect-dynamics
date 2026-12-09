# Reproduce the NavMs ion-exit series

The source is a set of molecular-dynamics trajectories deposited by Yury Trofimov, Anton Chugunov and Alexander Vassilevski. The study concerns ion selectivity in the bacterial sodium channel NavMs. The sodium and potassium excerpts are separate simulations at an applied transmembrane voltage of −100 mV. The deposited source and our derived coordinate summaries are distinct from the earlier Vₒ rotary-pump simulations. [Study](https://pubmed.ncbi.nlm.nih.gov/40494350/) · [Source data, CC BY 4.0](https://doi.org/10.5281/zenodo.14979942)

## Fast route with the deposited measurements

In the repository root, use Python 3, NumPy, scikit-learn and openpyxl. These last packages also support the shared utilities from earlier phases. The probability models use fixed L2 logistic regression on standardized training observations. The inputs directory already contains the reduced atom-based measurements.

```sh
OPENBLAS_NUM_THREADS=1 python -B reproducibility/channel_exit/score.py --out /tmp/uad-channel-scores
diff -u results/channel_exit/scores.tsv /tmp/uad-channel-scores/scores.tsv
python -B reproducibility/channel_exit/verify.py
```

## From the original coordinates

Add MDTraj 1.11.2. Matplotlib is used for the visit plot. The main archive is 11.7 GB. The acquisition script uses validated HTTP ranges and ZIP64 offsets to extract only the two initial GRO topologies and the first 1,024 complete XTC frames from each trajectory member. It verifies each GRO with the ZIP CRC. The published SHA-256 values also identify the exact uncompressed XTC prefixes. Allow roughly 1.3 GB for the coordinate files. The code uses the 1-based atom position in the topology file for identity; the GRO display serial wraps at 100,000.

```sh
python -B reproducibility/channel_exit/acquire.py /tmp/uad-navms
python -B reproducibility/channel_exit/extract.py /tmp/uad-navms /tmp/uad-channel-fresh/inputs
diff -ru results/channel_exit/inputs /tmp/uad-channel-fresh/inputs
OPENBLAS_NUM_THREADS=1 python -B reproducibility/channel_exit/score.py --inputs /tmp/uad-channel-fresh/inputs --out /tmp/uad-channel-fresh
python -B reproducibility/channel_exit/verify.py --out /tmp/uad-channel-fresh --raw /tmp/uad-navms
python -B reproducibility/channel_exit/identity_check.py --out /tmp/uad-channel-fresh
python -B reproducibility/channel_exit/plot_visits.py --out /tmp/uad-channel-fresh
```

## Output files

| File | Unit |
| --- | --- |
| phases.tsv | One ion species, late test checkpoint and horizon per phase; includes empty checkpoints. |
| predictions.tsv | One eligible tracked ion per phase and training condition, with every forecast and observed outcome. |
| scores.tsv | One model, test species, training condition and horizon. A lower Brier score means better probability forecasts. |
| inventory.tsv | Trajectory coverage, distinct ions, repeat visits, extended departures, and training/test overlap. |
| questions.tsv | All seven perspective questions and answers for each phase. |
| inputs/readings.tsv.gz | Measured oxygen counts, geometry, movement and future exit confirmation for every in-region ion at every stored frame. A zero delay means no confirmation within the available future (at most 40 frames). |
| inputs/visits.tsv | Contiguous in-region visits, endpoint censoring and sustained departure confirmation. |
| inputs/source_hashes.tsv | SHA-256 hashes of both topologies and complete coordinate prefixes. |

[Protocol frozen before scoring](PROTOCOL.md) · [Results and interpretation](../../notes/CHANNEL_EXIT_13059_14058.md)
