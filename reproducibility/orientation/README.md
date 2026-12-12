# Replay the orientation study

[Plain-language results](../../results/orientation/README.md) · [Design and sampler snapshot](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/40b6de13319b02d9532ae4cb90fda89f44b0f84d) · [Plan](PLAN.md) · [First block](../../phases/orientation/1005205-1105204.md) · [Last block](../../phases/orientation/5905205-6005204.md)

The plan and generator were committed before the scored run. The joint probability table is sampled directly. The program evaluates a case outcome once and reuses its frequency for the eight deterministic rules. A case is a simulated five-reading configuration. Five million parameter combinations are one model study. Simulated states A and B stand in for possible alternatives. The model assumes that both have probabilistically related measurements.

## Inspect one phase

From the repository root run `python -B reproducibility/orientation/read.py 6000000` with any integer ID from 1005205 to 6005204. Python and NumPy suffice. The reader replays 100,000 cases, checks the ten primary ledger entries, and prints eight perspectives, four checks, numerical comparisons and the next evidence requirement. Alternatively download [Explorer.html](../../results/orientation/Explorer.html) and open offline in a browser supporting BigInt. The slider holds the decision rules fixed and changes the shared failure probability.

For zero-based index $i$ subtract 1,005,205 from the phase number. Block $f=\lfloor i/100000\rfloor$ selects pair number $\lfloor f/5\rfloor$ in lexicographic order on target, local 1, local 2, local 3 and separate. The shared flip rate is $d=(1+(f\bmod5))/16$. The last five digits of $i$, including zeros, select the five pre-fault reliabilities $(34+3j)/64$. All 50 blocks contain 100,000 designs. The block pages present the first protocol and all million markers, without ranking by results.

## Probability model

Let $Y$ be a balanced binary state, $S$ an unknown orientation, and $E_0,\ldots,E_4$ independent signs whose probabilities of being positive are the five reliabilities. Apply the possible shared sign flip to the selected two errors to get $F_j$. The target is $Y S F_0$. Each of four reference readings is $S F_j$ before a possible direction change. Multiply the target and each reference to form the four votes. Their signs relative to the truth are $F_0 F_j$. The common orientation cancels. This is why one categorical sample over 16 outcomes represents a complete five-reading trial.

A set bit marks a correct vote. Bits 0 through 2 represent local references, bit 3 the separate reference. A target error toggles mask 15. Individual reference errors toggle 1, 2, 4 or 8. A paired flip toggles the exclusive OR of two masks. In both classes the same distribution $q$ describes the relative correctness pattern. In observed coordinates class B complements all four bits, so the score difference for record $k$ compares $q_k$ with $q_{k\oplus 15}$. Each action is antisymmetric under full complementation. The sampler can therefore tally correctness for both labels using one histogram. The tests do not learn labels from the simulated outcomes.

The ten distributions use the planned order. Original, no paired flip, paired rate plus 1/8, most reliable local reduced to a coin, other locals copied from local 1 before paired failure, 25% chance of local reversal, complete local reversal, local reversal plus 37.5% chance of flipping the separate reference, complete reversal of all references and a control averaging the original and its full complement. The conditional distribution for the last control is identical under the two labels. Partial reversal affects all three locals together. A complete reversal exchanges the class distributions.

The methods use only the original design probabilities, including the known pair and rate. The separate rule follows bit 3. The local majority rule takes the majority of the first three signs. For nominal marginal correctness $r_j$ and signed observed votes, ordinary squared-error matching uses weights $2r_j-1$, independence likelihood uses log odds and marginal sphere uses $\sqrt{r_j}-\sqrt{1-r_j}$. Joint likelihood uses all 16 probabilities. The symmetric rule uses a joint square-root profile after equal mixing over local directions. Agreement decides only when the two endpoint likelihoods agree strictly. Numerical ties within $10^{-12}$ receive half credit. The code tests complete symmetry, score identities and coverage separately.

## Why the correction works

Let $R$ reverse just the three local signs, leaving the fourth reference alone. Let $P$ and $Q$ be the distributions of observed votes for the two states. Use $P'=(P+RP)/2$ and $Q'=(Q+RQ)/2$. The symmetric decision compares the two square-root coordinates of $P'$ and $Q'$ for the observed record. The square root is increasing, so this compares the very same two probabilities as an ordinary likelihood decision.

The mixed likelihood decision maximizes the equal-weight mean of its original and reversed scores, since each observed record contributes its larger class mass. Its decision is unchanged by $R$, so the two scores coincide. No competing rule has a minimum larger than its own mean. Consequently the symmetric rule maximizes the minimum across these two directions, also allowing randomized competitors. This proof assumes equal class priors, equal costs and the stated pair of distributions. It does not confer protection against arbitrary shifts.

The local pattern after ignoring a common sign has four possibilities. For each pattern $j$ let $a_j$ and $b_j$ denote the joint masses of the pattern with the separate vote right and wrong, respectively. The separate rule gets $\sum_j a_j$. The symmetric rule gets $\sum_j\max(a_j,b_j)$. Its gain is

$$G=\sum_j\max(0,b_j-a_j).$$

If the pattern gives no information about separate errors and the reference is reliable at least half the time, the gain is zero. A paired failure can make a particular contradiction informative. The actual positive gain was verified against this formula in all five million designs. If the same fixed rule loses $L$ when the paired fault mechanism is absent, the break-even probability of the assumed model applying is $L/(G+L)$ for positive total. Multiplying this by $d$ gives the effective per-case flip-rate threshold along that line of mixtures. The [post-plan extension](extension.py) tests this threshold, copying after the error, and mixing uniformly over all nine other fault pairs at the original rate. Results of these checks do not add any phases.

The direct UAD chart separately maps symmetric and separate accuracy fractions $a,b$ to $(2a,2b,a^2+b^2-1)/(1+a^2+b^2)$. Dividing the first two coordinates by one minus the third recovers the inputs. We checked this on all 50 million sampled and 50 million exact pairs. It cannot manufacture extra discriminating information. The [Lean file](Proofs.lean) checks seven algebraic steps involving averaging, minimum, excess mass, independence, complete reversal, transfer and chart recovery. The probabilistic interpretation above and the simulator are outside the formalization. Run `lake env lean ../orientation/Proofs.lean` in the built [Lean project](../lean/README.md). Lean 4.19.0 reported only propext, Classical.choice and Quot.sound.

## Decision thresholds and storage

The primary score is the smaller expected accuracy in settings 0 and 6. Require a gain of at least 0.01 against both the separate and joint rules on that minimum, a nominal cost no greater than 0.05 versus joint and minimum symmetric coverage of 0.90 across both directions. No statistical significance claim across designs is appropriate. Samples have separate noise even when exact expected scores tie. Taking a minimum of sampled scores tends to depress the result. The primary tests use exact probabilities.

Each gzip file in [ledger](../../results/orientation/ledger) contains 100,000 ordered rows of ten little-endian unsigned 16-bit integers, exactly 2,000,000 bytes uncompressed. The [audit](../../results/orientation/audit.json) lists the fields. Divide the first eight entries (twice correct plus ties) by 20,000 for accuracy fractions and the last two by 10,000 for decision fractions. The repository stores these primary score ledgers, all aggregate tables and replay code. The transient 1.6 GB all-outcome file is regenerated by the sampler. It has shape (5000000,10,16) in C order, using little-endian unsigned 16-bit counts. [Checksums](../../results/orientation/checksums.tsv) cover all 50 raw blocks and primary ledgers.

## Full replay

Tested on little-endian Linux with GCC 14.2, OpenMP, Python 3.12.16, NumPy 2.3.5, pandas 2.2.3, SciPy 1.17.0, Matplotlib and Node 24. Use a clean checkout because derived tables and pages are regenerated. The sampler uses about 1.6 GB of temporary disk per full pass. AVX-512 is optional. On other architectures remove the vector-width option. Scalar replay can be much slower.

```sh
cd reproducibility/orientation
set -eu
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
tmp=$(mktemp -d)
g++ -std=c++17 -O3 -march=native -mprefer-vector-width=512 -fopenmp sample.cpp -o "$tmp/sim"
OMP_NUM_THREADS=8 "$tmp/sim" 0 5000000 "$tmp/first"
OMP_NUM_THREADS=5 "$tmp/sim" 0 5000000 "$tmp/second"
cmp "$tmp/first" "$tmp/second"
sha256sum "$tmp/first"
python score.py "$tmp/first"
python eeg.py
python refit.py
python extension.py
python verify.py "$tmp/first"
python viewer_check.py
python read.py --pages
python plot.py
```

The first two arguments are the starting index and count. Any extra argument selects disjoint timing counters and should be omitted for scored runs. For phase index $i$, condition $w$ and repetition $j$ from 0 through 4,999, the counter is $(10i+w)5000+j$. The SplitMix64 finalizer in [sample.cpp](sample.cpp) produces two 31-bit uniforms per counter using separate halves of the output. One is assigned to each label. These are indexed pseudorandom draws with no reuse of counters across phases. Frequencies are counted by vectorized cumulative comparisons against the 15 thresholds and first differences. Thresholds are floored at scale $2^{31}$, whereas the analytic scores use unrounded model probabilities. Scores are aggregated from histograms, avoiding repeated calculation of identical decisions. The workload counts cases and shared-rule evaluations, not separate model fits.

- The eight-thread sampling loop took 57.094 seconds. The five-thread repeat took 74.965 seconds. These measurements include histogram writes and scalar spot checks, and exclude compilation, scoring, analysis and publication. Both output SHA-256 hashes were `a83155da70f6050fb0c6613369b210b6eb934a425dd6bfd78192b27f42f0e822`.
- The vector sampler compared 10,000 phases per run with a scalar implementation. [verify.py](verify.py) independently constructs the two labels and both orientations for 155 protocols including both ends of every block. It checks probability tables and regenerates histograms by search rather than cumulative counting. An early read attempted to inspect the last block before it had been written. All checks were rerun after the files were complete. Omitting the raw path verifies compact ledgers, replay and EEG calculations without rebuilding the full raw file.
- The JavaScript [viewer test](viewer_check.py) checks 57 complete phase histograms, sample scores, coverage, exact expectations, navigation and the phase 6,000,000 slider in Node. It does not test browser layout. The largest absolute Monte Carlo score error across all rules and conditions was 2.844 percentage points. No null observation exceeded the three-point alert. The largest absolute overall null discrepancy was below 0.00017 points.
- The [block summaries](../../results/orientation/families.tsv) and [paired comparisons](../../results/orientation/paired.tsv) count designs. Other scores are fractions except explicit counts, EEG voltages and coordinates. NA marks an undefined threshold or conditional fraction.

## EEG transfer check

Use the archived [condition averages](../../results/eeg_no_report/participant_means.tsv) and [N2 maps](../../results/eeg_no_report/n2_channels.tsv) from the [Cohen et al. study](https://doi.org/10.1093/cercor/bhae415). [Earlier preprocessing](../eeg_no_report/README.md) describes the channels, data selection and reference. Compute the mean of 67 and 83 ms minus the mean of 17 and 33 ms by person and task. Exclude the intermediate delay. Sort by archive ID, preserving the earlier project split. Train on the first 15 and test on the later 25. The source component definitions and prior project results were already known. No independent external cohort is available.

For amplitudes use the direction of the training mean. For the 14-channel N2 map subtract each person's across-electrode mean and take the dot product with the mean centered training map. Score correct ordering of the two physical conditions. There are no tied test decisions. Exchanging the two condition labels reverses every decision. The first three signs also give a majority. The [EEG script](eeg.py) supplies exact binomial intervals and a paired percentile interval from 50,000 test-person resamples, seed 6005204. The additional [refit analysis](refit.py) resamples training and testing people within their separate groups using matched task indices, 50,000 replicates and seed 6005205. Neither addresses other study sites or multiple exploratory comparisons.

The exploratory pattern correction uses the first 15 people's predictions from internal leave-one-out fits. For each unlabeled local pattern it reverses the N2 spatial vote only when more training cases were wrong than right. It retains that vote on ties and unseen patterns. This decision estimates group-specific errors without knowledge of the simulator's probabilities. The source and target measurement mechanisms may differ. The test predicts a physical delay and cannot identify a private experience.
