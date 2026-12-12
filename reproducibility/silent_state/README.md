# Reproduce phases 905,205–1,005,204

[Study results](../../results/silent_state/README.md) · [Plan and model frozen before the full run](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/d58954e6c3e2dda8e03f2e649cd1f82ee077fb68) · [Phase 1,000,000](../../phases/silent_state/Million.md)

## Read a phase

Open the downloaded [Explorer.html](../../results/silent_state/Explorer.html) offline in a modern browser with BigInt support. It replays the case generator, displays all eight methods, switches between sampled and enumerated results, and varies the reliability of the independent direction check. For the full response tree and four checks, run this from the repository root with any number from 905205 through 1005204.

```sh
python -B reproducibility/silent_state/read.py 1000000
```

The reader needs Python and NumPy. It reads the score ledger and computes exact expectations for the given phase. The ten [block pages](../../phases/silent_state/) show the first design in each family. The final block also shows the milestone and final experiment.

## Protocol

Subtract 905205 from the ID. Divide by 10,000. The integer quotient selects one pair from the ten lexicographically ordered pairs of local, distributed, temporal, open and directed channels. The four remainder digits $a,b,c,d$ give the following illustrative parameters.

| Parameter | Formula | Meaning |
|---|---|---|
| $u$ | $0.10+0.09a$ | Open answer availability |
| $r$ | $0.55+0.04b$ | Fidelity of an open answer when obtainable |
| $g$ | $0.025(1+c)$ | Half the strongest passive difference |
| $h$ | $0.05(1+d)$ | Probability of losing both channels in the chosen pair |

Both states enter with no voluntary signal during the interval. No prior probability for entering this stratum is estimated. We use equal class weights throughout. A positive trace under A has probability $0.5+kg$ for $k=1,0.8,0.6$ and under B probability $0.5-kg$. The second answer has availability $0.10+0.90u$ and conditional fidelity $0.5+0.85(r-0.5)$. A faithful response is affirmative under A and negative under B. The product distribution is formed first, then a failure of probability $h$ resets both chosen channels to zero. Zero means low for a passive observation and unavailable for an answer. This induced dependence prevents treating all five observations as independent. There are $2^3 3^2=72$ possible records. This provisional model assumes a direct mapping between experience and ideal recall. A real delayed answer can be affected by many other factors.

Conditions are in [model.py](model.py) order. The weak conditions quarter $g$. Positive bias converts 25% or 60% of the open or directed negative probability into positive probability among available answers. A common failure replaces the entire record with zeros 40% of the time. Passive reversal negates $g$. No recall sets answer availability to zero. The copy condition duplicates the local reading before pair failure. The null assigns the same equal mixture of the two nominal distributions to both classes. Each condition starts from nominal and applies only its named changes.

## Decisions, geometry and the limit of identification

For nominal class probabilities $P,Q$ over 72 records, all methods compare an A score to a B score. Ties within $10^{-12}$ are undecided. Every rule stays fixed across test conditions.

1. Ordinary minimizes squared error to the one-hot observation, maximizing $P_i-\lVert P\rVert^2/2$ for class A and analogously for B.
2. Reports uses the marginal likelihood of the pair of later responses, including missingness.
3. Passive uses the marginal likelihood of the three passive bits.
4. Independent adds five log marginal likelihoods, ignoring dependence.
5. Marginal sphere adds five square roots of marginal probabilities. Equal weights amount to a common score scale.
6. Joint sphere maps each complete profile to coordinatewise square roots on the unit sphere. At the observed one-hot record it compares $\sqrt{P_i}$ to $\sqrt{Q_i}$. Because the square root is increasing this is the full likelihood decision. The implementation checks that identity.
7. Agreement computes the joint decision under each passive direction. It decides only when both strictly favor the same class. If both likelihood differences have the same strict sign, every convex mixture has that sign. An undecided record remains in the denominator.
8. Mixture compares the likelihoods averaged over the two directions with equal weights.

The inherited UAD chart independently maps the joint and agreement scores $a,b$ to $(2a,2b,a^2+b^2-1)/(1+a^2+b^2)$. We check unit length, inversion and the signed difference for one million sampled and one million expected pairs. It preserves ordering. It cannot choose the correct labels when they are interchangeable.

Let $v$ be the probability of choosing A under A and $w$ the probability of choosing A under B, giving an abstention half a vote. Balanced accuracy is $H(v,w)=(v+1-w)/2$. In the no-report condition, exchanging the passive directions swaps the two whole class distributions, including failures. For **any** fixed rule, including a randomized one,

$$H(v,w)+H(w,v)=1.$$

Their minimum cannot exceed 0.5, attained by a fair coin. This is a worst-case guarantee over two specified worlds, not an empirical bound on the human brain. It does not require the worlds to be equally likely. Their average is an expected score only under equal weighting. An independent source of direction information breaks this symmetry.

Given passive accuracy $t>0.5$ in the correct direction and probability $p$ of independently identifying it correctly, oriented accuracy is $pt+(1-p)(1-t)$. A score of at least 0.60 requires $p\ge 0.5+0.05/(t-0.5)$. When $t<0.60$ this is impossible. No reliability is inferred from the human studies. The added [calibration calculation](calibrate.py) goes beyond the plan. With $n$ odd independent examples, symmetric label error $e$, and vote probability $q=(1-e)t+e(1-t)$, use the binomial majority probability $b$. If direction changes independently between calibration and use with probability $d$, set $p=d+(1-2d)b$. This describes possible operating conditions. A larger calibration set cannot by itself ensure transfer.

[Proofs.lean](Proofs.lean) verifies seven algebraic statements on scores, their bounds, sign preservation and the UAD chart. It assumes the swap for the accuracy calculation. [model.py](model.py) checks that assumption numerically on every design. Lean does not verify biological assumptions or code. With the [Lean 4.19.0 project](../lean/README.md) built, run `lake env lean ../silent_state/Proofs.lean` inside reproducibility/lean. The run reported only propext, Classical.choice and Quot.sound.

## Replay and audit

Tested on little-endian Linux, Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, Matplotlib, GCC 14.2 with OpenMP and Node 24. Replay in a clean checkout as generation replaces derived results. Human calculations use published counts in [human.py](human.py). No new waveform or individual clinical records are needed.

```sh
cd reproducibility/silent_state
set -eu
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=7
tmp=$(mktemp -d)
g++ -std=c++17 -O3 -march=native -fopenmp -fPIC -shared sample.cpp -o "$tmp/sim.so"
python run.py "$tmp/sim.so"
OMP_NUM_THREADS=4 python run.py "$tmp/sim.so" verify
python human.py
python summary.py
python verify.py
python calibrate.py
python read.py --pages
python viewer_check.py
python plot.py
```

- Each 5,000-design gzip block expands to 3,200,000 bytes of little-endian unsigned 16-bit integers, shape (5000,10,2,8,2) in C order. The axes are phase, condition, true label, rule, and statistic. The last two entries give twice the number correct plus deferrals, and number decided. Divide the former by 10,000 and the latter by 5,000 within each label, then average across labels. Conditional accuracy equals one half plus the excess score over one half divided by coverage. It is undefined at zero coverage. NA entries in the tables preserve this distinction.
- The [sampler](sample.cpp) uses the high 32 bits of a SplitMix64 finalizer with disjoint counter ranges for every simulated case. Each draw selects one entire five-reading record. Thresholds use the floor of cumulative probability times $2^{32}$. Exact expectation sums over unrounded probabilities of all 72 records, for 144 million phase-condition-label-record cells. The two thread counts produced identical raw ledgers with SHA-256 `4ab11575597d6cb441bd3d0c4ce5a5363f98e5ffb6f9c985084222cacccf42b2`.
- A [separate path enumeration and NumPy replay](verify.py) checked 101 phases, including both endpoints and the millionth, matching 32,320 stored entries. It recomputes probabilities separately and reuses the scoring definitions for the replay. A [Node check](viewer_check.py) compares an independent JavaScript implementation with 23 full ledgers and exact scores, including the milestone. It tests navigation and slider calculations with a minimal document stub. Browser layout was not checked.
- No sampled null exceeded the three-point alert, and the largest absolute pooled null departure was 0.0041 percentage points. Across all comparisons the largest score departure from expectation was 2.4775 points. An initial audit of observed cases with perfect agreement coverage had no such groups. We replaced that empty-subset check with the bound $|s_{joint}-s_{agreement}|\le (1-c_{agreement})/2$ on every score pair. No simulation or planned criterion changed.
- The decision filter uses exact scores and coverage. Against each benchmark separately require a one-point gain on the minimum over the first five conditions, at most five points lost on nominal and minimum coverage of 50% over those five. [criteria.tsv](../../results/silent_state/criteria.tsv) breaks down the joint comparison and the report-only check. [conditions.tsv](../../results/silent_state/conditions.tsv) uses pooled accuracy on decided cases. Outputs use fractions except count and ID fields. Scores across designs are related. Magnitudes and thresholds describe this grid only.

## Human counts

[Bajwa et al. Table 3](https://doi.org/10.1038/s41598-025-12695-z) supplies the cross-tabulation of two reports in a fixed order. We count an impression, vague content or vivid content as some positive indication on the open item. Only yes is positive on the second item. Neither a missing nor an uncertain response counts as a definite no. The authors' combined categories are retained separately in the report. Repeated attempts within individuals prevent interpreting all 52 as independent participants.

[Bodien et al. Tables 2 and 3](https://doi.org/10.1056/NEJMoa2400645) supply the six test-route strata. Use pooled weights $93/353,138/353,122/353$ for fMRI only, EEG only and both. The reweighted proportions describe the same route mix, with no adjustment for selection, center, test timing or other differences. For each both-assessed union $U$, enumerate all nonnegative triples of unique fMRI, unique EEG and intersection counts adding to $U$. The outer limits are for those tables alone. Neither study supplies truth labels for the simulated silent recordings.
