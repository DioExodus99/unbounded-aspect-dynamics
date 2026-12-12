# Reproduce the UAD warning experiment

[Plain-language results](../../results/fault_check/README.md) · [Design plan](PLAN.md) · [Plan and sampler commit](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/a2a6c2ae3a99659bc1b20221f451a642f54fc833) · [Previous model](../orientation/README.md)

## Read a phase

From `reproducibility/fault_check` run the following with Python and NumPy. The first command generates the full question, rival explanations, ten comparisons, coverage, four checks, eight perspectives, sphere coordinates and limits for any ID in range. It replays the pseudorandom cases and checks five differences against the saved row. The second command checks all compressed files and an independently constructed sample of 604 phases. The last command also requires Node.

```sh
python read.py 10000000
python verify.py
python viewer_check.py
```

The [offline HTML reader](../../results/fault_check/Explorer.html) reconstructs the cases from their identifier without downloading the ledgers. It shows expected and simulated scores and lets you change the false-positive rate after removing the shared problem. The Node test compared its JavaScript against Python at 56 phases, including every block, the endpoints and the audit example. It exercised navigation, mode and slider functions using document stubs.

## What one phase changes

Subtract 6,005,205 from the identifier. Divide by 600,000 to get a zero-based block and remainder. Divide the block by five to get the pair number and the rate index. The pairs are the ten lexicographic pairs of target, locals 1–3 and separate reference in that order. The probability of a paired flip is one plus the rate index divided by 16, ranging from 1/16 to 5/16. Divide the first remainder by 100,000 to get the monitor index 0–5 from [the plan](PLAN.md). The last five digits, including leading zeros, set the five pre-event reliabilities in order. Each digit $j$ gives $(34+3j)/64$. All reliabilities exceed one half.

This defines 300 groups of 100,000 configurations and one overarching question. Each configuration has its own generative law or physical channel labeling and pseudorandom counters. Equivalent relabelings and equal decisions are possible. No information from the hypothetical true state reaches an alert or a decision. The decision rules know the nominal distribution, an optimistic assumption.

## Where the information comes from

Take a balanced binary label and a common unknown sign. Multiply them by the target's independent noise sign. Each reference carries the common sign and its own independent noise. With probability $d$ invert both members of the named pair. Multiplying each reference by the target cancels the common sign. Retain the fourth comparison as the vote, and record which of the first three comparisons is the odd one out, or whether all agree. A common reversal of the three locals leaves that pattern unchanged. The warning depends only on the shared flip event, with conditional rates $s,r$ for its presence and absence.

[model.py](model.py) enumerates the four pattern probabilities $g_j$. For example $g_0=abc+(1-a)(1-b)(1-c)$ for the three local sign reliabilities $a,b,c$. Let $p,q$ be the target and separate reliabilities. In the absence of the paired fault, correctness is independent of the pattern with probability

$$
h=pq+(1-p)(1-q),\qquad 2h-1=(2p-1)(2q-1)>0.
$$

Encode the four patterns as 0 to 3, add 4 for a correct separate vote and add 8 for a warning. Before adding a warning, the clean masses are $(1-h)g_j$ and $hg_j$. The five possible single flips permute the eight cells by bitwise XOR with 4, 1, 2, 3 and 4 respectively. A pair applies both permutations. Multiply the clean and event masses by their event and alert probabilities, then add them. This gives 16 outcomes in each condition. The same distribution holds for each label. [verify.py](verify.py) separately enumerates all 32 sign combinations, both common directions and both labels, with explicit sign products.

The eight actions are fixed from the original distribution. Seven alternatives to always keeping the separate vote use disagreement, the alarm, a fixed reversal at relevant alarms, a product of conditional likelihoods given correctness, the joint square-root profile, a guarded reversal or agreement between guarded and joint. The guard needs a warning and a strict preference for reversal both at nominal values and with $d/8,s/2,r+1/16$. Agreement defers on disagreement. Read [the definitions and ten conditions](PLAN.md) in their fixed order.

Keep earns one for a correct vote and zero otherwise. Invert does the opposite. Ties and deferrals earn half and have zero decision coverage. The fallback for an unsupported cell keeps the vote. Decided accuracy excludes deferrals. All pass counts use enumerated probabilities and tolerance $10^{-12}$, with unrounded scores. Empirical means use the same cases across all rules. The nine-condition minimum is taken for each design before averaging. The null has a fair vote independent of the other observations.

### Why an extra observation can help

For a pair that changes vote correctness, define $u$ and $v$ as masses of no-event and event records in one observed pattern and flag cell, before splitting by correctness. Inverting instead of keeping adds

$$
[(1-h)u+hv]-[hu+(1-h)v]=(2h-1)(v-u).
$$

The sign is determined by $v-u$. For a pair that preserves correctness, keeping is optimal. Consequently target and separate reliabilities change the size of gains but cannot change the joint or guarded action table in this grid. [summarize.py](summarize.py) enumerates all 300,000 remaining settings and checks both extreme choices of these reliabilities. It gives each result multiplicity 100. The [tables](../../results/fault_check/tables.tsv) use K for keep, I for invert and D for defer, in order all agree, local 1, local 2 and local 3 differs. There are 39 joint and 7 guarded tables with fixed names.

When warning off and on split a pattern into right and wrong masses $(a,b)$ and $(c,d)$, the best attainable nominal contribution rises from $\max(a+c,b+d)$ to $\max(a,b)+\max(c,d)$. Equality occurs whenever both cells admit a common optimal action. Scoring checks the identity in every phase. The square-root transform is increasing and makes the same comparisons as direct likelihood. For each pair of joint and pattern scores $A,B$, UAD also records the unit-sphere chart

$$
(X,Y,Z)=\frac{(2A,2B,A^2+B^2-1)}{1+A^2+B^2}.
$$

Recover $A,B$ by dividing $X,Y$ by $1-Z$. Their ordering is preserved. The run checked all 600 million sampled and enumerated score pairs, including sphere norm and ordering. The largest norm or recovery error was $6.67\times10^{-16}$ or less.

### Why the strict guarantee fails

When no shared error is present and the warning is independent of the other noise, keeping has accuracy $h$ in every pattern and warning cell. Let $x$ be the total probability inverted and $y$ the total deferred. The loss is

$$
h-\{h(1-x-y)+(1-h)x+y/2\}=(2h-1)(x+y/2).
$$

With $0<r<1$ and all five reliabilities interior, every observation cell has positive clean probability. Exactly zero loss then forces every action to keep. Raising $r$ by 1/16 produces this situation for all six settings. A positive nominal improvement against the separate vote and zero clean-case loss cannot both hold for such a fixed decision rule. This conclusion depends on independence, uniform clean reliability and the half-credit convention. A measured flag of ordinary vote errors could break those assumptions.

[Proofs.lean](Proofs.lean) checks nine algebraic statements, including the reliability identity, inversion, zero-loss implication, splitting inequality, cost ordering and chart recovery. They passed with Lean 4.19.0 and the [pinned dependency](../lean/lake-manifest.json), using only standard foundations reported by `#print axioms`. The mapping from data to assumptions, enumeration, sampling and empirical conclusions are outside those formal proofs. Follow the [Lean setup](../lean/README.md), then run from `reproducibility/lean`.

```sh
lake build
lake env lean ../fault_check/Proofs.lean
```

## Additional analyses

[tradeoff.py](tradeoff.py) is exploratory. For each flagged pattern $j$, let $G_j$ be the nominal gain of always inverting there and $C_j$ the loss on clean cases at $r+1/16$. Choose independent inversion probabilities $t_j$ in $[0,1]$ to maximize $\sum G_jt_j$ subject to $\sum C_jt_j\le b$. Unflagged answers stay fixed. The allowed losses are 0, 0.1, 0.5 and 1 percentage point. Allocate in decreasing order of positive gain per cost and allow a fractional last choice. The code checks feasibility and the upper bound $\lambda b+\sum_j\max(0,G_j-\lambda C_j)$ to $10^{-11}$ for the active pairs. For the other four pairs, every inversion has nonpositive gain. This calculation reuses the grid and adds no numbered phases. It has no rare-event requirement.

[eeg.py](eeg.py) checks hashes on the [archived condition means](../../results/eeg_no_report/participant_means.tsv) and [spatial data](../../results/eeg_no_report/n2_channels.tsv). It subtracts the mean at 17 and 33 ms from the mean at 67 and 83 ms. P1, N2 and P3b amplitudes give the local signs. Mean-centered N2 over 14 channels gives a spatial template. For each of the first 15 training participants we predict from the other 14. Alert on local patterns with more wrong than right spatial predictions. Empty patterns and ties do not alert. Fit the template using all 15 and evaluate on the remaining 25 in both tasks. Confirm agreement with the [earlier pattern counts](../../results/orientation/eeg_exploratory.tsv). Exact binomial intervals condition on training. Deleting one training participant at a time tests sensitivity to that choice. Shared EEG features and tasks prevent treating these as independent measurements. See the [EEG provenance and limitations](../../results/eeg_no_report/README.md).

## Full replay and audit

Use a clean checkout. The following regenerates tracked outputs, including machine-specific timing records. Keep at least 11 GB of free temporary space. Recorded environment was Linux x86-64, GCC 14.2 with OpenMP and AVX-512, Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, pandas 2.2.3, Matplotlib 3.10.8 and Node 24.24.0. Leave Python assertions enabled. Omit `-mprefer-vector-width=512` on platforms where unsupported. The C++ scalar fallback takes longer.

```sh
cd reproducibility/fault_check
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
tmp=$(mktemp -d)
g++ -std=c++17 -O3 -march=native -mprefer-vector-width=512 -fopenmp sample.cpp -o "$tmp/draw"
OMP_NUM_THREADS=8 python batch.py "$tmp/draw" "$tmp"
OMP_NUM_THREADS=7 python batch.py "$tmp/draw" "$tmp" verify
python score.py "$tmp"
python verify.py "$tmp"
python eeg.py
python tradeoff.py
python summarize.py
python plot.py
python viewer_check.py
python read.py --pages
```

[sample.cpp](sample.cpp) generates two 31-bit integers per mixed 64-bit counter, one per label, 5,000 counters per condition. The cumulative thresholds are floored after scaling by $2^{31}$. This is a discrete Monte Carlo approximation. The model expectations are computed separately in double precision. One 16-cell histogram per condition suffices for scoring every method. Across 30 million phases the 4.8 billion counts occupy 9.6 GB as little-endian unsigned 16-bit integers before reduction. Each of the 50 blocks is 192,000,000 bytes. The full SHA-256 digest in block order is `d2a394c3077a6571650faef1903f3d77f6d93c7bef9593247c6075e86b4e064a`.

- [batch.py](batch.py) compares block and full digests across the two thread counts. The first and last phase of every thousand were also sampled by the scalar implementation, giving 60,000 checks per pass. Timings with file hashing were 389.165 and 419.973 seconds. Verification uses the same counters and tests reproducibility.
- [score.py](score.py) stores 100 [gzip ledgers](../../results/fault_check/ledger), each 300,000 rows by five signed little-endian 16-bit entries. Divide by 20,000 for a score difference as a fraction. Columns are joint minus separate and joint minus pattern under nominal conditions, then joint minus separate with no fault, rare fault, and no fault plus extra false alarms. Read [checksums](../../results/fault_check/checksums.tsv) for raw and compressed digests. Recompression may vary by platform.
- [verify.py](verify.py) replays the first and last of every 100,000, three milestones and phase 6,614,695. All 604 matched the full case counts and compact rows. All 100 ledgers and all 50 raw block digests matched. The interactive reader also passed its separate check.
- Largest absolute sample versus expected gaps across individual scores and coverage were 3.032 points and 2.512 points respectively. No sampled null gap exceeded three points. The largest departure of any pooled null rule from 50% was 0.000134 percentage points, below the 0.1 point stop criterion. These extremes describe simulation variation across a large grid. They give no sampling uncertainty for a human population.

**Audit correction.** An early scoring assertion assumed that zero false positives prevented the joint rule from affecting clean cases. Phase 6,614,695 showed an unflagged reversal. The revised audit checks the exact clean-loss identity for joint and the zero-false-positive equality for guarded. Scoring restarted from the first block using unchanged draws, design and thresholds. A separate replay harness call initially passed both scores and coverage into the score encoder. It now passes scores alone. The checks above refer to the completed reruns.
