# Reproduce phases 305,205–405,204

[Results](../../results/dream_control/README.md) · [Plan fixed before calculation](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/4d29572a2a5f66b8d8f1328c065fb30e973771ab) · [Proposed test](TEST.md)

The published studies and their reported findings were known in advance. The plan fixed the five calculation grids and main comparisons. The individual count bound, two-task awakening comparison and illustrative scoring examples are exploratory additions after planning. They add zero numbered phases. This is a secondary analysis with no recruitment or newly recorded physiology.

## Replay

Run at the repository root. The archived inputs are sufficient. Tested with Python 3.12.16, NumPy 2.3.5, pandas 2.2.3, SciPy 1.17.0 and Matplotlib 3.10.8.

```sh
export OPENBLAS_NUM_THREADS=1
code=reproducibility/dream_control
out=$(mktemp -d)
python -B "$code/build.py" "$out"
python -B "$code/verify.py" "$out"
MPLBACKEND=Agg python -B "$code/figure.py" "$out"
diff -u results/dream_control/SHA256SUMS "$out/results/dream_control/SHA256SUMS"
sha256sum -c results/dream_control/SHA256SUMS
python -B "$code/read.py" 325205
```

[Lean setup](../lean/README.md). After preparing that project and building its UADSphericalDNE module, run `lake env lean ../dream_control/Proofs.lean` and `lake env lean ../dream_control/Crossing.lean` from reproducibility/lean. The checks verify mathematical implications under their stated assumptions. Study design, printed statistics, task validity and subjective experiences are outside those proofs.

## Count, inputs and provenance

A setting is a particular combination of measured inputs and analysis choices. Each setting opens ten questions. Every question includes baseline readings A and B and the signed difference A − B under each of two sensitivity checks. Each group of ten starts with a root question. The next nine require a valid root measurement even if the root contrast is zero or negative. The reader uses the setting and [question definitions](questions.py) to recover Who, What, Where, Why, When, How, If and Can, the opening evidence and the stop rule. Check the [plan](PLAN.md) for the grid axes. The 50 templates yield 100,000 distinct prompt strings on 10,000 settings. Many questions share observations, and some parameters cancel from particular contrasts. No row count is a sample size.

| Inclusive phases | Calculation | Compressed table |
|---|---|---|
| 305,205–325,204 | Response thresholds and unknown overlap | [Insight](../../results/dream_control/insight.tsv.gz) |
| 325,205–345,204 | Weighting six components of control | [Volition](../../results/dream_control/volition.tsv.gz) |
| 345,205–365,204 | Report timing and missing content | [Timing](../../results/dream_control/timing.tsv.gz) |
| 365,205–385,204 | Scored responses and hypothetical missed answers | [Dialogue](../../results/dream_control/dialogue.tsv.gz) |
| 385,205–405,204 | Limits when a candidate ability is unmeasured | [Bounds](../../results/dream_control/limits.tsv.gz) |

[Analysis](analysis.py) includes numerical facts transcribed from the cited studies. [Fixed comparisons](anchors.py) recomputes the summary tables. Published team task counts and the DREAM episode inventory are checked by SHA-256. No participant identities or narratives are added.

**Insight.** [Ableidinger et al.](https://doi.org/10.1111/jsr.70181), Table 1, Methods and Results, during-pandemic columns only. A denotes frequent recognition. B denotes frequently recognizing and influencing a dream. The cutoff labels correspond to the four boundaries between five ordered frequency responses. At the monthly cutoff, use the published first-only count as defined in Methods. No other joint cells are supplied directly. For other scenarios, set the two margins to a and b, L = max(0,a+b−N), H = min(a,b). Set overlap to L + floor(q(H−L)) and obtain the other three cells by subtraction. The scenario grid uses integer counts, even when a quantile would be fractional. The actual reconstructed monthly table is a separate summary. The ±50 stresses shift the two response totals in opposite directions and recalculate the overlap. They do not track changes by real individuals.

**Volition.** [Dresler et al.](https://doi.org/10.3389/fpsyg.2013.00987), six subscale means in Table 1. A composite is a weighted mean using [these weights](../../results/dream_control/weights.tsv). Equal weight reproduces the printed overall ratings within rounding. Raw profile distance is Euclidean distance between vectors of each score multiplied by the square root of its weight. The spherical alternative divides each vector by its own norm before taking chord distance. This drops overall magnitude. Compare proximity decisions, not the numerical distance scales. Weight scenarios explore definitions. Their frequencies are not estimates of how people value different abilities.

**Timing.** [Kussé et al.](https://doi.org/10.1111/j.1365-2869.2011.00939.x), Tables 2 and 3. For included count T, usable U and theme-positive H, the completed fraction under assumed missing credit q is (H + q(T−U))/T. Pool counts or average the daily fractions equally. Observed usable share is H/U. The two extreme fractions are H/T and (H+T−U)/T. Day omissions leave at least two days. The authors' delay bins are anchored to scored stage 1 onset. They do not each guarantee that stage at the probe. The group comparison uses day one only. People contributed repeated reports. Do not use simple independent-trial confidence intervals here.

**Dialogue.** [Konkoly et al.](https://doi.org/10.1016/j.cub.2021.01.026), published Table 2. [Phase 55 transcription](../phase55_dream_continuity.py) assigns the 50 left-right Morse trials to Germany, consistent with the journal table. Multiply each team's category counts by the specified factor. US multiplier is 1. Divide by the weighted total. Score known correct signals on all attempts and on definite answers. The scenario adds assumed correct fractions from ambiguous and silent trials. These latent outcomes were never measured. Equal-task sensitivity preserves the team total, replacing its category proportions by the unweighted mean across that team's task rows.

**Limits.** [DREAM](https://doi.org/10.1038/s41467-025-61945-1) data from [Turku](https://doi.org/10.6084/m9.figshare.23335604.v1) and [Oudiette/Lacaux](https://doi.org/10.6084/m9.figshare.22210684.v1). Read the existing [inventory](../../results/dream_probe/inventory.tsv) with the earlier [matching rules](../dream_probe/SOURCE_MATCH.md). Retain all 369 known outcomes, including one with no matched waveform. Exclude 11 missing labels. Weight each report equally or compute within-person proportions then average people in that stratum. People can contribute to several stages. E = p₂ + u p₁ + v p₀, where p₂ is recalled content, p₁ impression only and p₀ reported absence. u and v are sensitivity credits. Some extreme settings deliberately invert the normal interpretation. With hypothetical ability rate C, overlap ranges from max(0,E+C−1) to min(E,C). These probabilities are scenario inputs. Neither ability nor causal necessity is observed.

## From paired statistics to a minimum count

This follow-up uses the paper's two reported paired t statistics with the same 10 people. For planning set each difference to waking minus lucid. For carrying out an intention set it to lucid minus waking. Let S be the sum of signed differences, Q their sum of squares, and k the number strictly positive. For positive S the sum over positive observations is at least S. Cauchy–Schwarz therefore gives S² ≤ kQ. Using the usual sample variance yields

```math
t^2 = \frac{(n-1)S^2}{nQ-S^2},
\qquad k \ge \left\lceil\frac{n t^2}{n-1+t^2}\right\rceil.
```

Ties do not count. With n = 10 and lower rounding endpoints 6.45 and 3.85, at least nine and seven people respectively have the specified signs. At least 9 + 7 − 10 = 6 have both. Equivalently, eight positive differences permit at most t = 6, and six permit at most t = √13.5. Both maxima fall short. These are sample constraints conditional on the printed paired tests being correct. They cannot identify the people. The weaker means-and-SEM check uses the triangle inequality for the standard error of a paired difference, allowing ±0.005 for each printed mean and SEM. It requires at least two with both signs even without the reported t values. [Exact calculation](crossing.py) · [Lean proof](Crossing.lean) · [Rounding sensitivity](../../results/dream_control/crossing.tsv)

A deterministic one-dimensional model in which both abilities increase monotonically with the same state value cannot produce opposite strict rankings within one person. Noise, reporting bias, context-dependent scales and different waking constraints remain alternatives. [Model identities and counterexamples](Proofs.lean)

## Sphere arithmetic and checks

Every pair is also encoded by [UAD spherical DNE](../lean/UADSphericalDNE.lean). Divide counts by 10,000, keep the other units at scale 1, then write the scaled pair as a,b. Set r = a²+b² and store (X,Y,Z) = (2a,2b,r−1)/(1+r). Divide X,Y by 1−Z and restore scale to recover A,B. This chart preserves both magnitudes and their ordering, a tie with arithmetic. This differs from the lossy six-coordinate normalization in the volition branch. The ledgers record 12 significant digits, printing values under 1e−12 as zero. Strict sign reversals require a change across ±1e−10. The [audit](../../results/dream_control/audit.tsv) uses unrounded values.

[Verification](verify.py) checks checksums, row counts, distinct wording, root links, numeric consistency, sphere inversion, branch identities and key aggregate calculations. The digest list covers the 100 phase pages and all TSV and TSV.GZ results. The figure can be regenerated independently. File compression and last-place digits may vary across software builds.
