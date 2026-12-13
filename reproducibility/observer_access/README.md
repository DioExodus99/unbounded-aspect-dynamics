# Replay and audit

[Plan](PLAN.md) · [Results](../../results/observer_access/README.md) · [Blocks](../../phases/observer_access/README.md)

From the repository root, with Python 3.12 and NumPy 2.3.5, read one complete experiment or export the numerical trace. The reader independently reconstructs the program or parameters, actions, thresholds, exact scores, simulated counts, dependence sensitivities, spherical likelihood representation and corresponding stored decision byte. The text view covers who, what, where, when, how, why, if and can, with four checks. An abstention scores half. Its frequency is one minus coverage.

```sh
python -B reproducibility/observer_access/read_access.py 2000000000
python -B reproducibility/observer_access/read_access.py 2000000000 --json
```

Use a disposable checkout for the audit below because it writes regenerated summaries. It requires g++ with C++17 and OpenMP under Linux. Keep Python assertions enabled. The audit checks contiguous coverage, every block digest and decision histogram, the compiled code plus plan fingerprint, null and mirror sums, and the raw outcomes and scores of selected full experiments. [Verification record](../../results/observer_access/verification.json) lists all selected IDs. The all-byte audit checks integrity. Independent resimulation is restricted to the reported IDs.

```sh
python -B reproducibility/observer_access/verify_access.py
python -B reproducibility/sensory_summary.py observer_access
python -B reproducibility/observer_access/structure.py
```

For a full recomputation use an empty output tree with a copy of the relevant reproducibility source directories and keep the originals for comparison. Run `python -B reproducibility/observer_access/run.py` first. Existing complete blocks resume after fingerprint verification. Use ACCESS_THREADS to set the number of workers. The build uses a temporary directory. A full rebuild simulates trillions of examples. For recovery also run followup.py before sensory_summary.py in an empty tree to supply matched_ending.json. [Source](observer.cpp) shares the sampling primitives from [grid.cpp](../recovery/grid.cpp). A compiler may flag an unused renamed entry point lacking an explicit return. It is never called.

## Byte layout

Each gzip stream decompresses to one byte per setting in strictly increasing phase order. An offset is the ID minus the first ID on the block. The companion JSON records SHA-256 of the uncompressed bytes, exact and sampled totals, histogram, selected control checks, and a counter-based reproducibility fingerprint. No per-person data are stored.

| Bit value | If set |
|---:|---|
| 1 | Passes exact primary screen |
| 2 | Exact pass plus the specified extra gain |
| 4 | Passes the same screen using sampled counts |
| 8 | at least one policy difference for each of the two unseen headings |
| 16 | accuracy below chance in environment 4 |
| 32 | At least one primary accuracy is below chance |
| 64 | Every primary accuracy reaches 55% with independent errors alone |
| 128 | Every primary accuracy reaches 55% with shared errors alone |

Primary environments are 1–3. The last two bits check accuracy alone. See the [plan](PLAN.md) for the additional stress requirement, effects and coverage rule. The JSON arrays run by environment then metric. For the first four columns, divide by settings times 2097152 for exact or 26624 for sampled. Columns are joint accuracy, probe, move, and joint coverage. The dependence totals are ordered by independent then shared, each with environments 1–4, using half the joint denominator.

## Interpretation

Equal priors and a known nominal response law are strong assumptions. These are conditional probabilities in finite synthetic models. No intervals over a human population are implied. Exact values decide the primary screen. Comparing all paired decisions with sampled decisions reveals cutoff sensitivity. The stored verification record also gives the largest sampled versus exact difference in joint accuracy across the whole run.

For a pair of likelihoods u and v, let d = 1 + u² + v². The UAD inverse stereographic coordinates are X = 2u/d, Y = 2v/d and Z = 1 − 2/d. Hence X − Y = 2(u − v)/d has the same sign as u − v, and division of X and Y by 1 − Z recovers the inputs. This establishes order and tie preservation analytically. Numerical checks use the same observations and report the maximum inverse error. No new Lean verification was run. Changing the distance, rounding or discarding a coordinate could change an estimator.
