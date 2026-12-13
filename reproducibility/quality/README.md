# Reproducing the warning quality study

[Results](../../results/quality/README.md) · [Advance plan](PLAN.md) · [Frozen Git revision](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/ff4d1efaa1ecdf17480c34b431b0cc3159ed2855) · [Previous model](../fault_check/README.md) · [Phase directory](../../phases/README.md)

## Replay first

From `reproducibility/quality`, use Python 3.11 or later and NumPy. Keep assertions enabled. The reader checks the archived scores and generates the question, competing explanations, four primary checks, eight perspectives, uncertainty, controls, conditional follow-ups and scope for the selected profile. The second command checks all 200 ledger files and independently replays 514 settings. The JavaScript test uses Node.

```sh
python -B read.py 100000000
python -B verify.py
python -B viewer_check.py
```

The [standalone HTML reader](../../results/quality/Explorer.html) includes a separate implementation using BigInt. Save the raw file and open it in a modern browser. It generates the same indexed outcomes locally. It has no access to the compressed ledgers. The 106 JavaScript checks compared test counts, training counts, actions, expected and sampled scores, decisions, cutoff and exploratory action against Python. They exercised navigation, condition and slider callbacks with document stubs. A local Chromium launcher lacked its browser executable, so there was no rendered-browser verification. [Optional Playwright test](browser_check.py) uses an installed Playwright Chromium.

## Profile and simulated cases

Subtract 36,005,205 from the phase number. Zero-pad to eight digits. For group j, the first four digits give unflagged numerators b = 144 + 8d. The last four give decrements k = 16d. The flagged numerator is b − k. The denominator is 256. Every clean table has a unique inverse to those eight digits for fixed labels. Groups are all agree, or local 1, 2 or 3 differs, first without a warning then with a warning. Every group has equal weight. These are prescribed strata. The simulation draws correctness given that stratum, without simulating individual neurons or deriving the warnings from voltages.

[PLAN.md](PLAN.md) defines the ten environments, calibration partitions and decision order. In the original, rare and moved fault conditions, mixing a correct-vote probability p with its complement at rate m/16 gives p + (1/2 − p)m/8. This is the marginal correctness law. There is no sampled record of which particular vote suffered a fault. In each of 80 cells the first 625 and next 625 positions can be assigned opposite labels. Only correctness counts are needed. As the law is the same for both labels, the compiled loop omits explicit labels. Each condition contributes 10,000 test cases. The first four also contribute 8 × 64 calibration cases each.

[The generator](sample.cpp) uses a fixed 64-bit mixing permutation on an indexed arithmetic sequence, splitting each output into eight bytes, low byte first. In one profile the counter for cell j starts at 16,384 times the zero-based index plus 168j. Compare 1,250 bytes against the numerator. Calibration starts 160 words into each eligible cell and uses 64 bytes. Neither the calibration nor the next cell overlaps the test draw. A timing-only run adds 100,000,000 to the profile index. The packed and scalar implementations compare all counts at both ends of each thousand, 200,000 profiles per pass. The counter sequence makes the cases reproducible. It does not certify statistical independence. Only the C++ main function's include guard changed after the plan commit.

## Rules and exact score

Let a cell action a be 1 to keep, −1 to invert, and 0 to defer. For a correct-vote fraction p, the expected credit is

$$
C(p,a)=\frac{1+a(2p-1)}{2}.
$$

The rule's score is the mean over the eight cells. The same expression applies to sampled proportions. The compiled scorer retains integer numerators over 4,096 for expected and 20,000 for sampled scores. It scores each of ten actions on the same outcomes per environment. Deferrals have half credit and no coverage. With equal strata, 90% coverage requires answering all eight cells. Ties keep the vote. The square-root likelihood comparison agrees with comparing ordinary probabilities because the square root is increasing.

The unconstrained joint rule inverts when p is below half in the original environment. The local rule also requires p at most half in checks 2–4 separately. Pooled considers every eight-bit mask of inversions. For each mask M it computes the score change

$$
G_w(M)=\frac{1}{8}\sum_{j\in M}(1-2p_{wj}).
$$

It maximizes original gain subject to nonnegative gains in checks 2–4, breaking ties by fewer inversions then smaller unsigned mask. Thus every exact local solution is feasible for pooled. Exact pooled also dominates any calibrated mask that truly meets those constraints. A calibration draw can still select a different mask with better performance elsewhere. The learned rules use only calibration counts to choose actions. We then evaluate those fixed actions with the known probabilities and separate test sample. We use the same exact keep and pattern baselines for everyone.

The reader reports a conditional standard error for the original pooled gain over keep. It uses the square root of the sum over cells of $((a_j-1)/8)^2 p_j(1-p_j)/1250$. This uses paired cases, fixed actions and the independent-draw approximation. It quantifies simulated measurement noise, excluding between-profile variability, model uncertainty and uncertainty in the training sample. The exact decision has no sampling tolerance.

## How much change can the rule tolerate?

In one flagged cell let p be its clean correctness rate, q the corresponding quiet rate, and t the exchanged fraction. Define the quiet-cell case by interchanging p and q. The two mixed rates always sum to p+q. The inversion gain for the first cell is

$$
1-2[(1-t)p+tq]=(1-2p)-2t(q-p).
$$

Sum this expression over the inverted cells with the same weights. Let g be the aggregate clean gain and s the difference between that gain and the gain under full exchange. Then $G(t)=g-st$. Because the pooled constraint gives $g\geq0$, the gain stays nonnegative over [0,1] if $s\leq g$. Otherwise the largest safe exchange is $g/s$. The [sensitivity table](../../results/quality/thresholds.tsv) uses integer comparisons on the 101 whole-percent exchange levels. It describes only the exchange axis and leaves the other tests separate.

The UAD direct sphere chart sends a pair of dimensionless readings to

$$
(X,Y,Z)=\frac{(2A,2B,A^2+B^2-1)}{1+A^2+B^2}.
$$

The planned comparison uses joint and pattern scores for every expected and sampled environment. Divide X and Y by 1−Z to recover both inputs. No ordering changed across two billion pairs. The largest absolute recovery or unit-norm error was $6.67\times10^{-16}$ or smaller.

In an **exploratory extension**, choose A = g and B = s. The sign of X − tY now determines whether the same rule still helps. No extra predictive information appears through the chart. [stress.cpp](stress.cpp) verifies the original average and subgroup decisions against the archived flags using a separate split into quiet and flagged subsets. It also checks gain recovery, the unit sphere and the sign at t = 0, 1/4, 1/2 and 1 for every profile. The largest chart error was under $2.23\times10^{-16}$. Re-optimizing the same 256 masks with all seven constraints after inspecting the results is an optimistic feasibility bound for these **fixed deterministic inversion masks**. The grid, known laws and uniform weights are required. Changing the constraints after seeing the answers adds no new phase or validation sample.

[Proofs.lean](Proofs.lean) checks 14 algebraic statements against the [pinned UAD Lean project](../lean/README.md), including mixture, cutoff, mirror identities, recovery, the affine decision on the sphere and the loss from inverting a better-than-chance cell. The first proof attempt for the new chart inequality needed both directions of the equivalence proved separately. The corrected module passed Lean 4.19.0 with no placeholder axioms. [Axiom report](../../results/quality/lean.log). The proofs do not certify the C++ sampler, EEG assumptions or an interpretation about experience.

```sh
cd ../lean
lake build
lake env lean ../quality/Proofs.lean
```

## Rebuild the numerical results

Use a fresh copy of the repository because batch mode writes results. The commands below assume Linux, GCC with OpenMP, a little-endian machine, eight available threads, Python with NumPy, SciPy, pandas and Matplotlib, and Node. The original build used GCC 14.2 with native AVX-512BW and DQ. Scalar builds can be considerably slower. A raw block uses 224 MB and is deleted after processing. The final ledger files occupy about 284 MiB. Avoid comparing compressed hashes between unrelated gzip versions. Compare raw hashes.

```sh
set -eu
work=$(mktemp -d)
aux=$(mktemp -d)
g++ -std=c++17 -O3 -march=native -fopenmp sample.cpp -o "$work/draw"
g++ -std=c++17 -O3 -march=native -fopenmp score.cpp -o "$work/score"
g++ -std=c++17 -O3 -march=native -fopenmp stress.cpp -o "$aux/stress"
cp "$work/draw" "$work/score" "$aux/"
export PYTHONDONTWRITEBYTECODE=1
OMP_NUM_THREADS=8 python batch.py "$work" first
OMP_NUM_THREADS=7 python batch.py "$work" repeat
OMP_NUM_THREADS=6 python confirm.py "$work" "$aux"
OMP_NUM_THREADS=3 "$aux/stress" "$aux"
python summarize.py "$work" "$aux"
python verify.py
python eeg.py
python plot.py
python read.py --pages
python viewer_check.py
```

Keep the release [timings and sample hashes](../../results/quality/runtime.json) for reference. Fresh timing logs in the two temporary directories are first.json, repeat.json and confirm.json. The combined published runtime file contains those three arrays keyed by name. To compare to the published sample hashes, run `python compare.py "$work" "$aux"`. Recompilation and replays are quality checks, never extra experiments.

### Audit record

Recovered first and repeat logs at the planned revision covered all 100 blocks. A fresh six-thread pass regenerated and rescored every block. All three sets of 100 SHA-256 sample hashes matched. The third run checked every output ledger byte, each per-rule reduction after folding threads, decision frequencies, exceptions and numerical extrema. This removes reliance on the partial progress message in the earlier conversation.

| Pass | Threads | Sampling seconds | SHA-256 seconds | Scoring seconds | Additional comparison seconds |
|---|---:|---:|---:|---:|---:|
| First | 8 | 85.69 | 15.18 | — | — |
| Repeat | 7 | 96.92 | 15.38 | 69.10 | — |
| Confirmation | 6 | 93.33 | 15.40 | 67.01 | 4.94 |

The confirmation loop took 181.29 seconds including handling files. The separate post hoc mask search took 18.00 seconds. One independent Python verification took 6.62 seconds. Some processes overlapped. The same arithmetic can cost very different amounts in another model. Timings exclude research design, report production and publication.

The Python verifier checks all 600,000,000 uncompressed ledger bytes against the saved hashes and independently reconstructs 514 complete profiles, including first and last of every million, round ten-million milestones, and both null exceptions. The full replay selects masks with direct matrix multiplication, applying all tie rules. A maximum absolute sample-to-expectation gap of 3.10836 percentage points occurred over all ten billion rule-condition scores. The null flags cover two configurations because several rules made the same decisions. The planned stop threshold refers to the aggregate null, which passed. [Verification results](../../results/quality/replay.tsv)

### Reading the data

Files in [ledger](../../results/quality/ledger) contain 500,000 consecutive rows each, in phase order. Each row has three little-endian signed 16-bit integers. The first two store original sampled differences in units of 1/10,000 for pooled minus keep and learned pooled minus pooled. The last is a bit field, low to high, for pooled pass, local pass, learned pooled pass, pooled pass plus all transfers, learned pooled pass plus all transfers, pooled subgroup loss, learned pooled subgroup loss, and joint pass. The subgroup flags concern checks 2–4 whether or not a rule passed. Raw case streams are regenerated by index.

In [methods.tsv](../../results/quality/methods.tsv), mean_minimum takes the minimum over environments 1–8 within a profile before averaging. min_mean takes the minimum of the eight grid means. The worst cell is the lowest credit among 32 cells in environments 1–4. The comparison against keep is made separately per profile. The four individual transfer counts only include primary passes. The [worlds table](../../results/quality/worlds.tsv) provides wins, ties, losses and paired means for all ten environments. K, I and D in [action tables](../../results/quality/tables.tsv) indicate keep, invert and defer. Actions are ordered quiet groups 0–3 then flagged groups 0–3.

## Human data check

[eeg.py](eeg.py) reads the existing [14-channel N2 table](../../results/eeg_no_report/n2_channels.tsv), checks its SHA-256 digest and reconstructs the earlier four baseline scores. Data provenance, assignment by ascending retained ID, and limitations including the pilot reference discrepancy are in the [original UAD report](../../results/eeg_no_report/README.md). The physical mask delays and two tasks come from [Cohen et al.](https://doi.org/10.1093/cercor/bhae415). No new recordings were obtained.

For each participant, subtract the mean map at 17 and 33 ms from that at 67 and 83 ms and remove the across-electrode mean. Average the training maps to get the template. The sign of its cosine with a test map determines whether the delay ordering is right. Absolute similarity is unchanged if the two alternatives are exchanged. The threshold is the median absolute leave-one-out training cosine. At or below the threshold, invert only if strictly more than half the corresponding training predictions were wrong. Apply this rule without change to both evaluation tasks. Refit the entire process after deleting each training participant in turn. Exact binomial intervals describe error fractions conditional on the fitted rule and independent participants. Fisher comparisons are descriptive, with small samples, reused data and no familywise correction. A known delay ordering cannot serve as a direct label for subjective experience.
