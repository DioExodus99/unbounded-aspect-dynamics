# Replay and audit the 100,000 salt-timing questions

[Findings](../../results/taste_branches/stress/README.md) · [Bench decision](BENCH.md) · [Frozen plan](PLAN.md) · [Phase directory](../../phases/README.md)

## Reading a record

Within a branch there are 1,000 parameter settings. Each has ten related questions starting with ten distinct words. The first is a parent. A usable comparison with defined inputs opens nine diagnostics. Either sign or equality permits follow-up. If a source or required value is missing the build stops. A model result opens a computational branch only. The reader gives the parent answer and explicit evidence still needed to interpret a result in humans.

A and B are the two named quantities. Check 3 and check 4 recompute **A minus B** under the two conditions below. These four numerical fields share assumptions and can coincide. Each ledger is a gzip-compressed, tab-separated text table. The phase ID, parent, input vector, denominator where applicable, question, units, estimates, sensitivities, DNE coordinates and numerical error are retained. Page values use five decimals. Tiny values under 10⁻¹² are reported as zero in the numerical comparison fields. Every phase's eight perspectives can be regenerated using the reader. The word exercise enumerates all 24 permutations of four tokens. Two readings were selected for interpretation. The number of permutations is separate from the phase count.

| Branch in ascending order | Inputs in ledger order | Check 3 and check 4 | First and second 5,000 rows |
|---|---|---|---|
| [105,205–115,204 live](../../phases/105205-106204.md) | panel, descriptor, width in thirtieths, cutoff in tenths | minimum and maximum after deleting one person | [1](../../results/taste_branches/stress/live_1.tsv.gz) · [2](../../results/taste_branches/stress/live_2.tsv.gz) |
| [115,205–125,204 repeat](../../phases/115205-116204.md) | recipe, panel, descriptor, width, cutoff | minimum and maximum after deleting one person | [1](../../results/taste_branches/stress/repeat_1.tsv.gz) · [2](../../results/taste_branches/stress/repeat_2.tsv.gz) |
| [125,205–135,204 delivery](../../phases/125205-126204.md) | amplitude, design carry, actual carry, lag, stages | actual carry −0.05 and +0.05 | [1](../../results/taste_branches/stress/delivery_1.tsv.gz) · [2](../../results/taste_branches/stress/delivery_2.tsv.gz) |
| [135,205–145,204 sensor](../../phases/135205-136204.md) | shape, amplitude, oral carry, sensor carry, compression | sensor carry −0.05 and +0.05 | [1](../../results/taste_branches/stress/sensor_1.tsv.gz) · [2](../../results/taste_branches/stress/sensor_2.tsv.gz) |
| [145,205–155,204 recall](../../phases/145205-146204.md) | initial rate, retention, substitution, cue accuracy, rule | retention −0.10 and +0.10 | [1](../../results/taste_branches/stress/recall_1.tsv.gz) · [2](../../results/taste_branches/stress/recall_2.tsv.gz) |
| [155,205–165,204 assay](../../phases/155205-156204.md) | untouched rate, contact, removal, loss, lost class | half and twice the loss probability | [1](../../results/taste_branches/stress/assay_1.tsv.gz) · [2](../../results/taste_branches/stress/assay_2.tsv.gz) |
| [165,205–175,204 mixtures](../../phases/165205-166204.md) | rates 1 and 2, share 1, repetitions, mode | first share −0.10 and +0.10 | [1](../../results/taste_branches/stress/mixtures_1.tsv.gz) · [2](../../results/taste_branches/stress/mixtures_2.tsv.gz) |
| [175,205–185,204 order](../../phases/175205-176204.md) | start, position, history, retained slots, line | one fewer and one more retained slot | [1](../../results/taste_branches/stress/order_1.tsv.gz) · [2](../../results/taste_branches/stress/order_2.tsv.gz) |
| [185,205–195,204 sphere](../../phases/185205-186204.md) | recipe, panel, descriptor, width, cutoff | kernel width 0.125 and 0.5 | [1](../../results/taste_branches/stress/sphere_1.tsv.gz) · [2](../../results/taste_branches/stress/sphere_2.tsv.gz) |
| [195,205–205,204 decision](../../phases/195205-196204.md) | N, primary rate, control rate, margin, flips | half and twice N | [1](../../results/taste_branches/stress/decision_1.tsv.gz) · [2](../../results/taste_branches/stress/decision_2.tsv.gz) |

## Reproduction

Python 3.12.16, NumPy 2.3.5, pandas 2.2.3, SciPy 1.17.0, openpyxl 3.1.5 and Matplotlib 3.10.8 were used. Get data.xlsx from [Michel Visalli and Noëlle Béno, Mendeley Data v1](https://doi.org/10.17632/3j6h7mrxnf.1), CC BY 4.0. The hash in PLAN.md is mandatory. UAD supplies derived aggregate tables, code and interpretations. Work from repository root. Use an empty output directory.

```sh
dir=reproducibility/taste_stress
out=/tmp/uad-taste-replay
book=/path/to/data.xlsx
python -B "$dir/build.py" "$book" "$out"
python -B "$dir/verify.py" "$book" "$out"
python -B "$dir/followup.py" "$book" "$out"
python -B "$dir/bench.py" "$out"
python -B "$dir/figure.py" "$out"
python -B "$dir/branch.py"
python -B "$dir/branch.py" 130167
```

The last two commands use committed tables. The first of them checks every card and the second prints one. Use any number from 105205 through 205204. The independent calculation in verify.py shares the input grids and label definitions. It reads raw click events through openpyxl, enumerates the 16 binary patterns, uses convolution instead of recurrence, checks mixture probabilities with all response strings, reconstructs order templates, computes chord distances via the planar identity and sums binomial probabilities directly. All 400,000 numeric fields are compared at absolute tolerance 10⁻¹⁰. The verifier also checks numbering, page values, unique question strings, parent IDs, recovery and unit norm. These are alternative implementations within this project. They do not constitute external replication.

## Data and model definitions

**Live panels and repeats.** Use only ordered records from time zero to one terminal STOP. The first click starts the clock. TDS replaces the active label, while TCATA toggles the corresponding attribute. Beginning and finish fractions are time active in the chosen initial or final fraction of that record, divided by that window's length. Threshold ties qualify within 10⁻¹¹. Every selected recipe pair provided 50 matched people per panel. “Neither” and “both” refer to that descriptor. Conditional-looking event counts use the whole paired panel as denominator. Repeats follow the original block, so a change can reflect session position. Deletion extremes are robustness checks, never confidence intervals.

**Pulse and sensor.** Work in deviations around baseline one with unit time bins. Pass (a,−a,−ac,ac,0,0,0,0) through one or two identical causal filters. Set c=0 for the simple pair and c=s² for compensation. Fractional lag blends the current and previous output, with pre-trace residual zero. Terminal means the unshifted fourth output. Time sums and sums of squares use the displayed bins. The sensor model uses a single oral filter, then compresses by x/(1+k|x|) before the sensor filter. The mouth proxy precedes both compression and sensing. There is no measured oral sodium value. The independent swap calculation in bench.py uses two linear stages in both orders.

**Recall and sampling.** Retention blends the initial preference with guessing. Substitution blends this retained rate with a late-cue rate. The aligned cue uses the designated reliability, or one minus reliability for an inverse rule. The reverse input exchanges the probabilities. A neutral signal uses .5. Only the explicitly labeled independent-switch calculation multiplies the immediate and delayed marginals. For the assay, the sham adds a contact effect. Active sampling adds a removal effect as well. Losing a fraction of one outcome class changes the denominator among recovered cases. Lower and upper completions assign all missing responses to either option.

**Mixtures and schedule.** In a stable mixture, a person draws a response probability once. Under redrawing, the pooled probability applies independently each trial. Expected switches count adjacent changes. Unanimous histories use the first k−1 trials. The schedule uses the [published 32 synthetic templates](../../results/taste_branches/correction/mock_layout.tsv). For first-coded option A, log odds are b·x + q·o + g·line − c·o·last. Here x is half the start-code difference with H=+1, L=−1, positive control ±1 and identical reference 0. The sign o is +1 if A is presented first and −1 otherwise. The line sign is +1 when A uses line one. The last sample of the prior pair scores +1 for HH or a positive reference, −1 for LL or a negative reference and 0 otherwise. It resets at the block start. This arbitrary response law tests sensitivity to interrupted laboratory schedules.

**Spherical forecasts.** Map a nonnegative early and late occupancy pair (a,b) to (2a,2b,d−2)/d with d=1+a²+b². Withhold each person from the entire training set for a given prediction. The reference rate adds one success and one failure to the training counts. Weight neighbors by exp(−distance²/(2h²)), with two reference pseudo-observations. Compare raw distance to half the sphere chord. For points i and j the squared half-chord equals the planar squared distance divided by dᵢdⱼ. Multiplying it back by dᵢdⱼ recovers the raw rule. A fixed bandwidth therefore changes the effective local smoothing. Copy uses the original thresholded label. The fixed summary averages squared loss over four recipes per person in each panel. Its first approximate t interval treats held-out losses as fixed. The reported sensitivity in followup.json instead deletes one whole person, refits all predictions, and uses the jackknife standard error with a t multiplier. Folds overlap. These intervals are exploratory.

**Decision gates.** A symmetric flip rate e changes p into p+e(1−2p). Positive detection uses the exact upper tail at .5 with alpha .025. The quiet-control shortcut accepts neither tail significant at .025. Equivalence requires both upper-tail rejection at .5−margin and lower-tail rejection at .5+margin at .05 each. The control outcome can satisfy both difference and equivalence rules if measured precisely. Joint passage for probabilities a,b lies between max(0,a+b−1) and min(a,b). Their product requires independence. These calculations use one independent binary observation per unit. They do not validate a sample size for repeated observations.

## Mathematical scope

For each numerical row divide the two left and right values by one unit in the given scale and use the same [direct spherical DNE map](../../notes/PHASE_1353_SPHERICAL_DNE.md). Compare X and Y and invert by (X/(1−Z),Y/(1−Z)). The maximum recovery or norm residual was below 3 × 10⁻¹⁵. Ordering tied ordinary arithmetic. This reversible encoding is distinct from changing the distance used in the empirical forecast.

Follow [Lean setup](../lean/README.md). From reproducibility/lean run `lake env lean ../taste_stress/Proofs.lean` after building UADSphericalDNE. All ten declarations were checked using Lean 4.19.0. The audit reports only propext, Classical.choice and Quot.sound. The last three results are a post-grid analysis. Given squared-carry bounds l and u, balance the endpoint relative errors c/l−1 and 1−c/u. The resulting c=2lu/(l+u) attains the smallest uniform relative bound on that interval, for a positive excitation and a single filter with carry strictly between zero and one. The numerical follow-up evaluates 2,001 evenly spaced carry values for each interval. The proofs certify those algebraic statements. They cannot establish a particular laboratory response law.
