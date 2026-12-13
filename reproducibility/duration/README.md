# Replay and audit

[Plan](PLAN.md) · [Results](../../results/duration/README.md) · [Blocks](../../phases/duration/README.md)

From the repository root, with Python 3.12 and NumPy 2.3.5, read one complete experiment or export the numerical trace. The reader independently reconstructs the program or parameters, actions, thresholds, exact scores, simulated counts, dependence sensitivities, spherical likelihood representation and corresponding stored decision byte. The text view covers who, what, where, when, how, why, if and can, with four checks. An abstention scores half. Its frequency is one minus coverage.

```sh
python -B reproducibility/duration/read.py 1775774636
python -B reproducibility/duration/read.py 1775774636 --json
```

Use a disposable checkout for the audit below because it writes regenerated summaries. It requires g++ with C++17 and OpenMP under Linux. Keep Python assertions enabled. The audit checks contiguous coverage, every block digest and decision histogram, the compiled code plus plan fingerprint, null and mirror sums, and the raw outcomes and scores of selected full experiments. [Verification record](../../results/duration/verification.json) lists all selected IDs. The all-byte audit checks integrity. Independent resimulation is restricted to the reported IDs.

```sh
python -B reproducibility/duration/verify.py
python -B reproducibility/sensory_summary.py duration
python -B reproducibility/duration/followup.py
python -B reproducibility/duration/sensitivity.py
python -B reproducibility/duration/calibration.py
```

For a full recomputation use an empty output tree with a copy of the relevant reproducibility source directories and keep the originals for comparison. Run `python -B reproducibility/duration/run.py` first. Existing complete blocks resume after fingerprint verification. The directory named in DURATION_TEMP_DIR or RECOVERY_TEMP_DIR, as appropriate, is only for temporary executable and raw block files. A full rebuild simulates trillions of examples. For recovery also run followup.py before sensory_summary.py in an empty tree to supply matched_ending.json. [Source](grid.cpp) includes a scalar path and an AVX-512 acceleration path where supported.

## Byte layout

Each gzip stream decompresses to one byte per setting in strictly increasing phase order. An offset is the ID minus the first ID on the block. The companion JSON records SHA-256 of the uncompressed bytes, exact and sampled totals, histogram, selected control checks, and a counter-based reproducibility fingerprint. No per-person data are stored.

| Bit value | If set |
|---:|---|
| 1 | Passes exact primary screen |
| 2 | Exact pass plus the specified extra gain |
| 4 | Passes the same screen using sampled counts |
| 8 | environment 5 clears accuracy and coverage |
| 16 | environment 4 clears accuracy and coverage |
| 32 | At least one primary accuracy is below chance |
| 64 | Every primary accuracy reaches 55% with independent errors alone |
| 128 | Every primary accuracy reaches 55% with shared errors alone |

Primary environments are 1–4. The last two bits check accuracy alone. See the [plan](PLAN.md) for the additional stress requirement, effects and coverage rule. The JSON arrays run by environment then metric. For the first four columns, divide by settings times 1048576 for exact or 25600 for sampled. Columns are joint accuracy, short, long, and joint coverage. For the fifth column multiply by four after division to obtain the signed difference of long-minus-short A-choice changes between E and W. The best triples are worst-case score numerator, combined variation and ID. A score of −1 means no qualifying case.

## Interpretation

Equal priors and a known nominal response law are strong assumptions. These are conditional probabilities in finite synthetic models. No intervals over a human population are implied. Exact values decide the primary screen. Comparing all paired decisions with sampled decisions reveals cutoff sensitivity. The stored verification record also gives the largest sampled versus exact difference in joint accuracy across the whole run.

For a pair of likelihoods u and v, let d = 1 + u² + v². The UAD inverse stereographic coordinates are X = 2u/d, Y = 2v/d and Z = 1 − 2/d. Hence X − Y = 2(u − v)/d has the same sign as u − v, and division of X and Y by 1 − Z recovers the inputs. This establishes order and tie preservation analytically. Numerical checks use the same observations and report the maximum inverse error. No new Lean verification was run. Changing the distance, rounding or discarding a coordinate could change an estimator.


## All-row mathematical audit

Run `python -B reproducibility/timing_audit.py duration` after the ledger has been rebuilt. The independent implementation integrates each filter impulse by a geometric series, enumerates programs and checks the seven exact bits using the proved long-answer equivalence. It reads each stored byte, omitting only the binary result of the random trial screen. The sampled outcomes are checked separately on selected replays. See the [complete counts and digest](../../results/duration/exact_audit.json).
