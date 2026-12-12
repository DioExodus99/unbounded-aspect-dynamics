# Reproduce the control design study

[Results](../../results/control_design/README.md) · [Fixed plan](PLAN.md) · [Plan and engine snapshot](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/0edc0f259e3259fcc550e8f5613cf7bdb8fa1e8c) · [Earlier proposed experiment](../dream_control/TEST.md)

The simulation specification was fixed before scoring. The full enumeration of the stable/reversed pair, its equal mixture, the algebraic explanation of cancellation and the offline viewer are additional analyses. They add zero numbered experiments.

## Inspect one phase

Open the downloaded [Explorer.html](../../results/control_design/Explorer.html) locally in a browser that supports BigInt and gzip DecompressionStream. It regenerates each phase from the model and counter positions, with no network requests. The reader below uses stored results and independently enumerates all possible sequences in all ten settings. Run from the repository root.

```sh
python -B reproducibility/control_design/read.py 595205
python -B reproducibility/control_design/read.py 905204
```

Subtract 405205 from the phase identifier. The quotient on division by 10,000 identifies one family. The remainder, written as four decimal digits, selects one of ten manipulations each for cue, intent, scene and reporting. All families use the neutral reference. Family order follows the ten pairs of the five causes in lexicographic index order and five observation formats per pair in [model.py](model.py). Each page shows the first design regardless of its score. The final page also shows the last.

## What the five observations mean

The latent process has probabilities $c,g,s,k,r$ of cue recovery, goal adoption, correct selection, containment and response availability. The weak step has probability 0.45 and all others 0.90 before intervention. The scene loss rate is $l=0.05$ nominally. Each probe adds the five specified shifts to log odds. For $z=r(1-l)$ the masses in order are

$$
(zcgsk,\ zcg(1-s),\ zcgs(1-k),\ zc(1-g),\ z(1-c),\ rl,\ 1-r).
$$

These encode target only, other only, both, no attempt despite a cue, missed cue, lost scene and unavailable response. The observation format merges specified bins before scoring. Lost and unavailable are distinct latent events. The baseline selective probability is $0.95(0.45)(0.90)^4=0.28048275$ under either account. The other probabilities may already differ at baseline.

The five observations within a case are independent given cause and condition. Neither repeated-measures dependence in people nor arbitrary forms of informative missingness are modeled. A rule receives the two *nominal* distributions, never the test label. The conditions in order are nominal, cue log odds down 1.4, scene loss 0.36, containment log odds down 1.5, symmetric confusion of the first three outcomes, availability multiplied by 0.6, availability exchanged between accounts, shifts quartered, availability averaged and an equal-distribution control. Confusion retains 70% of each of the first three masses and sends 15% to each other one. The null averages the two nominal distributions within each observation, identically for both labels.

## What changed in the math

**Two kinds of geometry serve different purposes.** The direct UAD Dual Numerical Equivalency chart preserves two measured accuracy fractions $a,b$ as $(2a,2b,a^2+b^2-1)/(1+a^2+b^2)$. It recovers each fraction and preserves their ordering. It cannot create discriminating power. We checked all 5,000,000 joint versus conditional accuracy pairs.

The second representation acts on category probabilities before decisions are made. Let the two profiles be $P=(ru,1-r)$ and $Q=(tv,1-t)$, where $u,v$ are answer distributions conditional on a response. Map a probability vector to its coordinatewise square roots. Its Euclidean norm is one. The affinity is $B(P,Q)=\sum_i\sqrt{P_i Q_i}$ and our squared Hellinger convention is $H^2=1-B$. The exact split for one observation is

$$
H^2(P,Q) = 1-\sqrt{rt}-\sqrt{(1-r)(1-t)}+\sqrt{rt}\ H^2(u,v).
$$

The first three terms measure how often answers are available. Equal rates leave $rH^2(u,v)$. For five independent observations **multiply affinities first** and subtract that product from one. The content-only distance in the geometry file is a hypothetical comparison if all five answers were obtained. The conditional classifier can actually encounter fewer answers. The full nominal optimal accuracy lies between $1-B/2$ and $(1+\sqrt{1-B^2})/2$ using the five-observation affinity. For equal priors the optimum is half the sum of larger masses for each possible record. The bounds follow by comparing total variation with $1-B$ and $\sqrt{1-B^2}$, using the pointwise minimum and Cauchy–Schwarz respectively. They bound expected optimal accuracy. A realized sample score can be higher or lower.

These are standard probability tools. See [Hellinger distance](https://mathworld.wolfram.com/HellingerDistance.html) and [testing and product affinities](https://cmao35.math.gatech.edu/pdf/testing.pdf). The UAD extension is the separate availability calculation, combination of the two profiles and stress test against reversal in this design.

**Scoring.** For a recorded category $i$, ordinary uses $P_i-\lVert P\rVert^2/2$, equivalent to negative squared error up to scale and an additive constant. The joint sphere uses $\sqrt{P_i}$, conditional uses $\sqrt{u_i}$ for a response and zero otherwise. The template for a blend is the concatenation $(\sqrt{1-\lambda}\sqrt u,\sqrt\lambda\sqrt P)$. Its norm is one. Dot it with the correspondingly weighted one-hot observation, setting the content block to zero on a blank. The half rule uses $\lambda=1/2$. The log rules use the full and conditional log probabilities, with zero conditional vote on a blank. We round each A-minus-B score difference to units of $10^{-6}$ before summing the five contributions. A positive total favors A, a negative one B. Ties split equally.

## What cancels when direction is unknown

This is an exploratory derivation for two specific worlds. Let $p$ and $q$ denote the nominal probabilities of the entire five-position pattern of answers and blanks under A and B. Let $u$ and $v$ now denote the probabilities of the observed content **given that pattern** under A and B. Under reversal only $p$ and $q$ exchange positions. Give the original and reversed world one half probability each for a whole case, independently of the true cause. Equal prior probabilities on A and B and symmetric losses then give the likelihood difference

$$
(pu+qu)/2-(qv+pv)/2=((p+q)/2)(u-v).
$$

For a possible pattern the prefactor is positive. Only the sign of the conditional content difference matters. The conditional likelihood rule is therefore optimal for this mixture. In these independent observations its log score sums over answered positions. This result does **not** imply minimax optimality, a guarantee for other priors, or that a real report is missing at random. The result can fail when the route changes content, the world is learnable from other cases, or response directions are unequally likely. The half sphere is a blend of **scores**, a different calculation from averaging **probabilities of worlds**.

[Lean proofs](Proofs.lean) check eight algebraic statements, including the split with affinity factors treated as real inputs, the cancellation and order, and the inherited direct chart. They do not certify the simulator, scientific assumptions or observations. Lean 4.19.0 reported only propext, Classical.choice and Quot.sound for these declarations. Follow the [pinned Lean setup](../lean/README.md) to build UADSphericalDNE, then run `lake env lean ../control_design/Proofs.lean` inside reproducibility/lean.

## Full reproduction

Tested on little-endian Linux, Python 3.12.16, NumPy 2.3.5, GCC 14.2, OpenMP, Matplotlib and Node 24. Use a clean checkout as the generation commands replace derived files. AVX-512 is optional. On non-x86 omit the vector-width preference. The scalar path is slower.

```sh
cd reproducibility/control_design
set -eu
tmp=$(mktemp -d)
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=7
python model.py "$tmp/tables"
g++ -std=c++17 -O3 -march=native -mprefer-vector-width=512 -fopenmp engine.cpp -o "$tmp/engine"
"$tmp/engine" "$tmp/tables" "$tmp/run" 0 500000
sha256sum "$tmp/run"
python ledgers.py "$tmp/run"
python analysis.py
python human.py
python verify.py
python expectations.py build "$tmp/cells"
g++ -std=c++17 -O3 -march=native -fopenmp enumerate.cpp -o "$tmp/enumerate"
"$tmp/enumerate" "$tmp/cells" "$tmp/population"
python expectations.py score "$tmp/population"
python plot.py
python viewer.py
python test_viewer.py
python read.py --pages
```

- Input tables SHA-256 is `3eea0066964cef3be2729efb99e1e331818a45c91250da6430251543a4f16b1a`. The concatenated raw output SHA-256 is `0447244469d84a484d429be4df7f9b83e673d27e51b44b19cb2dbaa837771593`. Seven-thread and four-thread runs were byte identical. Compressed checksums can depend on gzip versions.
- The engine takes a zero-based starting index and count. An additional final argument `scalar` forces scalar execution. It uses disjoint counter ranges with the SplitMix64 finalizer. For each condition and truth it uses 5,000 draws per observation. Uniform draws use the upper 32 bits. Each threshold is the floor of a cumulative probability times $2^{32}$. Exact enumeration uses unquantized model probabilities and the same rounded scoring differences.
- Each gzip ledger decompresses to 2,400,000 bytes in C order. Read as little-endian unsigned 16-bit integers shaped (10000,10,2,6). Axes are experiment, condition, true cause and method in [model.py](model.py) order. Entries are twice correct plus ties among 5,000 cases. Divide by 100 for each side's percent, or sum both sides and divide by 200 for balanced percent. The ledger retains all aggregate scores. Individual draws can be regenerated.
- The engine compared vector and scalar results for 1,000 phases. [verify.py](verify.py) replayed the first and last phase of each family in NumPy, sharing model definitions. All 100 matched. For 50 prespecified first designs we also enumerated all outcomes in all ten conditions. The largest sampled versus expected fixed-rule gap was 1.365 percentage points. No null observation triggered the three-point alert. Every method's overall null was within 0.002 points of 50%.
- [enumerate.cpp](enumerate.cpp) independently sums outcome probabilities for every design in the original, reversed and equal-mixture calculations. All 50 first designs agreed with NumPy on the two component worlds. The largest gap between rounded conditional log decisions and exact mixture optimum across the grid was below 0.000002 percentage points. In [population.tsv](../../results/control_design/population.tsv), ties use a tolerance of $10^{-10}$ in accuracy fraction. The optimum assumes a rule that knows the relevant distribution. Each fixed classifier still uses its original templates.
- The offline viewer recomputes Monte Carlo scores from the compressed input tables in JavaScript. A Node test checked 840 side-specific entries across seven phases and navigation logic. It did not check browser layout.

## Human check and output units

The [source inventory](../../results/dream_probe/inventory.tsv) and [earlier protocol](../dream_probe/README.md) are from the [DREAM database](https://doi.org/10.1038/s41467-025-61945-1). We used only the Oudiette study's waking and N2 codes. Restrict to people with both stages. Pool training records separately by stage after completely withholding a test person. Add 0.5 to each category count before normalization. Apply all six rules to that person's individual records, average within each stage, average the two stages equally and finally weight people equally. Repeat after excluding unavailable records and recomputing eligibility. The three remaining categories are a reported absence, an impression without details and remembered content. The numerical content labels are categories, not ranks.

The reported 2.5th and 97.5th percentiles use 20,000 resamples of people with seed 905204, retaining fixed out-of-fold scores. They omit refitting uncertainty and dependence across training folds. They do not provide a population guarantee. Tables report accuracy percent or differences in percentage points unless the column counts designs, people or records. Geometry uses fractions. Negative control flags contain only the header when no score crosses the threshold. The method comparison threshold is a design filter. No adjustment or significance claim across the correlated grid is intended.
