# Reproduce Phase 19172

From the repository root, run with Python 3.12 and the NumPy/SciPy/scikit-learn environment used for the earlier ion analysis. The checked-in compressed trajectory, water-exchange table, pump angles and human trial table are the inputs. No external data download or participant holdout is needed.

```sh
output=$(mktemp -d)
OPENBLAS_NUM_THREADS=1 python -B reproducibility/definitive_answers/run.py "$output"
(cd "$output" && sha256sum -c -) < results/definitive_answers/SHA256SUMS
```

The script derives count bounds analytically, enumerates small sets, recomputes actual cone identities from decoded coordinates, verifies extrema using decimal arithmetic, and checks noisy questionnaire replies directly. Circle quantifiers are an illustrative control following Phase 19171. Two recorded frames certify a distinction that counts cannot make. This is retrospective analysis under stated assumptions.

[Protocol](PROTOCOL.md) · [Report](../../notes/DEFINITIVE_ANSWERS_19172.md) · [Trajectory provenance](../ion_shape/README.md) · [Pump study](../../notes/PUMP_STATE_17168_18167.md) · [Vision study](../../notes/FOCAL_VIEW_18168_19167.md)
