# Replay the four pilot design grids

[Results](../../results/taste_branches/correction/README.md) · [Laboratory proposal](PILOT.md) · [Locked plan](PLAN.md) · [Browse all 10,000 phases](../../phases/README.md)

These are synthetic checks of a design. Each case has five related questions. Start in the repository root using Python 3.12, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. No participant data or network access is needed. Use an empty output directory for an independent run.

```sh
out=/tmp/uad-correction
folder="$out/results/taste_branches/correction"
python -B reproducibility/taste_correction/run.py "$out"
python -B reproducibility/taste_correction/layout.py "$folder/mock_layout.tsv"
python -B reproducibility/taste_correction/verify.py "$out"
python -B reproducibility/taste_correction/draw.py "$folder"
python -B reproducibility/taste_correction/branch.py
python -B reproducibility/taste_correction/branch.py 99446
```

The last two commands read the committed tables. Run the branch reader with a phase number for its parent, gate, eight perspectives, estimates, alternate settings, scoped conclusion and next question. Without a number it checks all cards. The first phase of each group refers to a previously documented problem. Each computed child requires the indicated parent estimates to be available. A tie is a valid parent answer. Empirical interpretation remains closed. The eight perspectives ask who supplies the answer, what changed, where and when it applies, why the comparison matters, how it is scored, what happens if conditions change and what can follow.

| Phases | Cases | Checks 1 and 2 | Checks 3 and 4 |
|---|---|---|---|
| [95,205–97,704](../../results/taste_branches/correction/delivery.tsv.gz) | Amplitude × carry × lag × gain | Two window or exposure estimates in baseline concentration × unit volume | Difference at half and twice the line offset |
| [97,705–100,204](../../results/taste_branches/correction/choice.tsv.gz) | Start × finish × interaction × position weights | Two choice probabilities or a probability and chance | Difference with first named profile served first and second |
| [100,205–102,704](../../results/taste_branches/correction/missing.tsv.gz) | Rate × order shift × omission rate × omitted class | Recorded, planned or bounded fractions | Difference at half and twice the loss probability |
| [102,705–105,204](../../results/taste_branches/correction/repeats.tsv.gz) | People × trials × correlation × probability | Two rejection probabilities or a planning reference | Difference with correlation halved and halfway toward 0.50 |

Each tab-separated gzip file stores settings in the order listed above. A and B are named in each row. The difference column is A minus B. The four checks are explicit modeled quantities. Boundary settings can coincide with a check. The browse pages round to five decimals. For reporting, quantities below 10⁻¹³ in absolute value are treated as zero. The [full plan](PLAN.md) supplies exact grids.

## Calculations and cross-checks

- **Physical.** In the same-start comparison HH is on the positive-gain line and HL on the negative one. For the common finish use HH and LH in that order. The six-bin total is a finite capture, so some excess or deficit can lie outside the window. The verifier uses convolution and quarter-bin samples, separately from the recurrence. Verify full-area conservation for deviations from baseline. The gain is an illustrative concentration multiplier. It is unrelated to any particular instrument.
- **Choice.** For each pair, the logistic function takes the difference in program utilities plus or minus the position weight. Average after transforming. The verifier instead uses closed score differences b−c, b+c, b+h, b−h, c+h, c−h. Coefficients are arbitrary. The h term is why one cannot discard a pair just because its two-coordinate projection coincides with another. [Formal checks](Design.lean)
- **Missing.** Each order has half of planned weight. Multiply the affected class by one minus its omission rate. Extreme completions assign every unobserved valid answer in turn to either option. The verifier counts two lists of 40,000 mathematical opportunities per setting. These lists implement fractions exactly for this grid. There were no actual trials.
- **Repeated.** For ρ greater than zero each person's latent rate is beta with shape parameters p(1/ρ−1) and (1−p)(1/ρ−1). Answers are independent conditional on that rate. The count distribution for independent people is the convolution of their beta-binomial distributions. At ρ=0 use the binomial law. Reject at the largest lower count with null cumulative probability at most .025 or its upper reflection and beyond. The naive comparison uses the zero-correlation cutoff on the same correlated distribution. This is model-based planning with known parameters. For general background see [a beta-binomial sample-size treatment](https://doi.org/10.1016/j.jclinepi.2006.06.010). The verifier uses adjacent probability ratios and polynomial exponentiation and checks the count variance formula Nk·p(1−p)·[1+(k−1)ρ].
- **Layout.** Eight Williams-style rotations crossed with four order and line mappings give 32 demonstration templates. The verifier checks every directed adjacent transition four times, each pair once per template and every combination of position, within-pair order and first-coded line once per comparison. P+ and P− are placeholders for separately validated positive controls. The public file is unsuitable as a concealed allocation key. [Background on Williams designs](https://rdrr.io/cran/crossdes/man/williams.html)
- **Sphere.** For every unrounded pair a,b divide by one unit of the row's stated scale. With d=1+a²+b², use (2a/d,2b/d,(d−2)/d). Verify unit length, order and inverse (X/(1−Z),Y/(1−Z)). The maximum residual was below 1.3 × 10⁻¹⁴. The chart preserves the pair with a numerical tie against direct arithmetic. It adds no measured information. [Design coordinates](../../results/taste_branches/correction/sphere.json) separately map the signed half-differences in the two manipulated slots. The determinant test agrees with raw two-dimensional rank. The separate interaction column is needed for the three-term utility model.

The independent verifier checks 40,000 numerical fields at 10⁻¹⁰ absolute tolerance, IDs, questions, all 40 browse pages, the 100 null tables, the 24 word orders and schedule. For the algebraic checks, follow the [Lean setup](../lean/README.md). From reproducibility/lean run `lake env lean ../taste_correction/Design.lean` after building UADSphericalDNE. The five declarations passed under Lean 4.19.0 with propext, Classical.choice and Quot.sound. They concern exact identities over real numbers, separate from the empirical assumptions and floating-point replay.
