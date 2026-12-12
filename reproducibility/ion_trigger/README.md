# Reproduce phases 205,205–305,204

[Results and next experiment](../../results/ion_trigger/README.md) · [Original plan](PLAN.md) · [Energy addendum](ENERGY.md) · [Start browsing](../../phases/205205-206204.md)

## Counting correction and provenance

This is an exploratory reanalysis of previously scored UAD inputs. The [plan commit](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/906d97657824abada700d90c38f6d5f0344911c6) and [pump-work addendum](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/d433ede55ee48d74150619a152a2438f5c7f3d1d) preceded this run. Both reused EEG cohorts were familiar. The plan fixed the grids, broad comparisons and primary examples. Choices including the precise kernel scale, projections, probe thresholds and additional contrasts are implementation choices. The three-way chemistry comparison and field exercise came after scoring.

**Correction after the first pass.** The dream axes multiply to 4,000 configurations. The plan said 2,000. We paired both variants for every base setting, keeping the originally specified primary choice first. Each of the 2,000 base settings has ten questions, with both answers and both sets of perturbations in each row. Nothing was dropped or selected for performance. A phase counts one question at one setting. There are 50 question templates, 10,000 settings, 100,000 rows and 100 pages. The test-person index is one setting dimension. Shared participants, algebraic identities, repeated measurements and parameters irrelevant to some contrasts mean rows overlap heavily.

## Run from the repository root

Python 3.12.16, NumPy 2.3.5, pandas 2.2.3, SciPy 1.17.0, Matplotlib 3.10.8. The input tables are already in the repository. The underlying data sources, cohort selection and prior results are documented in [visual EEG](../eeg_no_report/PLAN.md) and [dream reports](../dream_probe/README.md).

```sh
export OPENBLAS_NUM_THREADS=1
dir=reproducibility/ion_trigger
out=$(mktemp -d)
python -B "$dir/build.py" "$out"
python -B "$dir/verify.py" "$out"
MPLBACKEND=Agg python -B "$dir/plot.py" "$out"
sha256sum -c results/ion_trigger/SHA256SUMS
diff -u results/ion_trigger/SHA256SUMS "$out/results/ion_trigger/SHA256SUMS"
python -B "$dir/read.py" 215232
```

The reader opens the published ledgers. Any phase ID in this batch is valid. The verifier checks 100,000 unique prompt strings, numbering, parent membership, page order, arithmetic and sphere inversion. It independently computes the main sight and dream results, the change in reversible work and the register disagreement count. The digest list covers the pages and numerical tables. Byte-level results can depend on platform, library and compression versions.

[Lean 4.19 setup](../lean/README.md). In a prepared copy of the repository's Lean project with the pinned mathlib and built UADSphericalDNE module, run `lake env lean /absolute/path/to/Proofs.lean`. The [six checked statements](Proofs.lean) concern real algebra, Boolean ambiguity and the sphere chart. They provide no proof about human physiology. No sorry or admitted claims.

## Reading a ledger

| Range | Evidence | Full data |
|---|---|---|
| 205,205–225,204 | Two-cation model | [Ions](../../results/ion_trigger/ions.tsv.gz) |
| 225,205–245,204 | Condition-mean EEG | [Time](../../results/ion_trigger/time.tsv.gz) |
| 245,205–265,204 | N2 sensor vectors | [Space](../../results/ion_trigger/space.tsv.gz) |
| 265,205–285,204 | EEG and reports | [Dreams](../../results/ion_trigger/dreams.tsv.gz) |
| 285,205–305,204 | Deterministic simulated states | [Memory](../../results/ion_trigger/memory.tsv.gz) |

The four computed checks are A, B, and A − B under two predefined changes. Delta is A − B in the main configuration. A perturbation can leave a calculation unchanged by construction. Strict reversals require opposite signs outside ±1e−10. Each group of ten starts with its parent comparison. Nine siblings require that root measurement to be defined, regardless of sign. Missing support, invalid input hashes or undefined training directions halt the build. [Question definitions](questions.py) and the [reader](read.py) expose Who, What, Where, Why, When, How, If, Can, the enabling observation and the evidence needed to move on. Causal and subjective claims stay closed.

Each row also uses the [UAD spherical DNE map](../lean/UADSphericalDNE.lean). Scale A and B by dividing by 10 for mV, kJ/mol and µV², otherwise 1. With a and b the scaled values and r = a² + b², record (2a, 2b, r − 1)/(1 + r). The inverse divides X and Y by 1 − Z and restores scale. This preserves ordering and both magnitudes under exact arithmetic, a tie with direct comparison. The separate square-root transform in dream prediction changes distances and can help or hurt. Ledgers use 12 significant digits, with values below 1e−12 printed as zero. The audit reports pre-rounding recovery error.

## Calculations

**Ions.** In [models.py](models.py), p is relative Na to K permeability. V in mV is 1000 RT/F times ln[(Kout + p Naout)/(140 + 12p)]. K only sets p to zero. Model peak shift is the equilibrium change times 1 − exp(−duration/τ). After removal multiply by exp(−20/τ). In a matched Na alternative, increase external Na by the K step divided by p. For 3 Na out and 2 K in, reversible work in J/mol cycles is RT[3 ln(Naout/12) + 2 ln(140/Kout)] − FV with V in volts, inside relative to outside. The sign follows from one net positive charge moved out. We approximate activities by concentrations, hold the intracellular values fixed and impose the baths. The voltage is a passive zero-current estimate. The calculation omits explicit pump current, counterions, calcium, magnesium, binding, buffering and feedback. Real baths require charge balance. No Na/K input is a proposed treatment. [Alternative permeability](alternatives.py) solves for p at the same target ratio. [Field exercise](field.py) uses arbitrary units, 4,096 generated samples and synthetic offsets orthogonal to all modeled spontaneous inputs.

**Time and space.** In [human.py](human.py) every contrast is longer minus shorter mask delay. Components use the original windows and physical µV, with no feature standardization. Fit direction on other people and project the test vector onto the unit direction. A positive margin orders the pair correctly. A larger margin need not mean a higher success rate across people. For the 14 N2 sensors, the full mean product equals the product of means plus the centered mean product. Omission checks recompute both means over the 13 retained sensors. Train on the first 15 or the remaining 24 of the later 25. Alternate odd and even training positions give stress results. The first split uses recording order to approximate the original window-selection group. See the [earlier discrepancies and limitations](../../results/eeg_no_report/README.md). No face ratings are available on ring trials.

**Dreams.** Outcomes on codes 0, 1, 2 are any = 1 or 2, content = 2, forgotten = 1 among 0 and 1, detail = 2 among 1 and 2. Those are report codes. Early and late are consecutive windows of L seconds ending L+2 and 2 seconds before file end. At each channel, use slow, alpha and residual spectral proportions or take their elementwise square roots before summarizing. Raw fractions always supply the eye block. Each block distance is squared Euclidean distance divided by 0.25², averaged over windows when concatenated. Sum the included blocks. The kernel is exp[−0.5 × (distance / width² + stage penalty × mismatch)]. The eye perturbation multiplies its squared distance by 0.5 or 2.

All observations of the test person have zero training weight. Give each training record equal weight or divide by its owner's eligible count and rescale to total training records. Prior π is (weighted positives + 0.5)/(training count + 1). With smoothing strength h and kernel-weighted counts, predict (weighted local positives + hπ)/(weighted local total + h). For Turku, h is 1 then 4 with no stage term. For Oudiette, stage penalty is 1 then 0 with h fixed at 1. Alternate results are in the alt columns. Stage only uses no distance blocks. Context uses stage and eye. Joint adds both O1 and C3. Mean squared probability error is averaged within person and then across people.

**Uncertainty.** Primary paired intervals are percentiles from 20,000 participant resamples at fixed predictions, seed 305204. They omit model-refitting uncertainty. Binomial intervals assume independent held-out orders conditional on a fixed training template. The other-24 folds share training people, so intervals there are descriptive only. No multiple-testing correction or general claim from screening the grid.

**Memory.** Start at x = 0, update x to r x + (1 − r)u, with input a during the cue and zero during the gap. The stored flag remembers a crossing. The current detector compares the present magnitude with threshold, tolerance 1e−12. A binary crossing flag cannot recover cue sign. The opposite pulse is one extra step with input −a. The design imposes memory in one model. It measures what a register can do and supplies no test of experience.
