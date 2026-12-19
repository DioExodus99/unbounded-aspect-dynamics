# What an outside observer can reconstruct from a pump record

**Try hiding the scale of the ion’s neighborhood.** Forty archived checkpoints have a smoothed water fraction of one half, so they all have the same contact angle of 45°. The actual counts of nearby water and protein oxygens were (1,1) twelve times, (2,2) twenty-seven times and (3,3) once. The same angle can describe three different physical neighborhoods in these records. This comparison concerns the contact angle. The full DNE vector also carries a rotor increment, for which we impose no assumed physical link to contact counts.

## What the records are

The [UAD analysis](https://github.com/DioExodus99/unbounded-aspect-dynamics/blob/main/notes/PUMP_STATE_17168_18167.md) uses two selected trajectories of a tracked release sodium from [Yasuda et al., Communications Biology (2026)](https://doi.org/10.1038/s42003-026-11442-y). These were molecular dynamics simulations of the sodium-transporting Vₒ rotary motor from *Enterococcus hirae* with imposed rotational pulling. They supply local oxygen counts within 2.5 Å of the tracked ion. The separate light-pump current experiment is excluded. These trajectories provide no human taste, neural or subjective measurements.

The input rows are UAD’s previously published derived records. The original [Phase 10058](https://github.com/DioExodus99/unbounded-aspect-dynamics/blob/main/notes/PHASE_10058_FORECASTING_ION_CONTACT_LOSS.md) and [reproduction guide](https://github.com/DioExodus99/unbounded-aspect-dynamics/blob/main/reproducibility/pump_state/README.md) explain the source workbook and conversion. The 1,000 selected checkpoints are unevenly spaced and come from just two runs. They are dependent. The source’s choice of checkpoints can itself convey information. These are masked reconstruction checks on existing data. Generalization to new runs remains untested.

| Local input | Source | Git blob |
|---|---|---|
| phases.tsv | [UAD checkpoints](https://github.com/DioExodus99/unbounded-aspect-dynamics/blob/main/results/pump_state/phases.tsv) | ee2d2d4c99d877eb2f51372a032b1ae8014e76dd |
| interruptions.tsv | [UAD sustained contact losses](https://github.com/DioExodus99/unbounded-aspect-dynamics/blob/main/results/pump_state/interruptions.tsv) | b96a1dc7c52b86c97a51f1d47113a8e107a36807 |

## 1. Reconstruct all count pairs compatible with each angle

Let W and P be nonnegative integer counts of water and protein oxygens and N = W + P. The archived DNE coordinates give a = x/(1−z). Recover q = sin²(a), where q = (W + ½)/(N + 1). Hide W and P. Enumerate every pair giving the recovered fraction within a tolerance, including a 10⁻⁹ allowance for numerical rounding. Where a second reading is specified, the decoder gets only its symbol in addition to q.

The assumption N ≤ 12 is illustrative. With exact q alone, P is uniquely recoverable at 709 of 1,000 checkpoints. In 214 cases even whether P is zero is unresolved. The 1,000 archived truths all lie in their corresponding sets. Changing the assumed maximum from 12 to 8, 16 or 24 changes the number of unique P values to 801, 421 or zero. The largest total actually seen here is six. Without an independent ceiling, multiplying both odd counts (2W+1, 2P+1) by an arbitrary odd positive integer leaves q unchanged.

| Radius around stored q | Angle only | Plus full total | Plus adjacent bands | Plus odd part |
|---|---:|---:|---:|---:|
| Numerical rounding only | 709 | 1,000 | 1,000 | 1,000 |
| 0.01 | 404 | 1,000 | 920 | 1,000 |
| 0.05 | 0 | 1,000 | 570 | 214 |

Entries count uniquely recovered P at cap 12. These are compatibility intervals centered on archived q, with the extra symbol treated as exact. No noise was injected. A guarantee against genuinely displaced readings requires a different calculation below. See [observed counts](observed.csv) and [all settings](masked.csv). Candidate sets are discrete. Do not fill in every integer between the extrema.

## 2. A seven-symbol measurement that keeps the missing scale

This extension was developed after inspecting the angle ties. It uses an extra property of the oxygen count. It cannot create that information from the angle.

- A simple choice is floor(N/2), the index of one of seven adjacent bands. Equal fractions require N+1 to be an odd multiple of half the fraction’s reduced denominator. Different compatible totals therefore differ by at least two.
- A stronger choice under fraction error is the odd part of N+1. Divide N+1 by two until odd. The possible labels are 1, 3, 5, 7, 9, 11 and 13. At the three observed 45° neighborhoods the labels are 3, 5 and 7 respectively.
- At q = ½ there are seven possible pairs under the cap, from (0,0) through (6,6). Any single added discrete symbol that separates them all needs at least seven values.

**Robustness proof.** Write m = N+1. For a fixed m the possible fractions are the odd numerators over 2m. Two different m with the same odd part have ratio a power of two. At the larger denominator, the smaller grid’s numerator becomes even and the larger grid’s remains odd. The nearest gap is at least 1/(2m) with m the larger value, at most 12 in a multi-total group. At the same m the spacing is at least 1/13. Thus the minimum gap is at least 1/24. It cannot be larger with seven symbols. At q = ½ every symbol is already occupied, and the allowed pair (5,6) gives q = 11/24, only 1/24 away. The odd-part rule attains that limit.

With an exact symbol and absolute error in q **strictly below 1/48** (2.0833 percentage points), nearest compatible decoding is guaranteed over all 91 possible count pairs. At the midpoint an ambiguity is possible. A full total permits error strictly below 1/26. Adjacent bands permit only 1/528. [Exact separations](separation.csv) give the closest witnesses. This mathematical encoding would be useful if an instrument already had the total but had to retain less data. A new physical sensor supplying the extra symbol independently has yet to be demonstrated.

## 3. Use time to recover hidden counts

This exploratory extension uses times plus q, with the same count ceiling. For each run, estimate a limit L in the other run by rounding up the largest observed absolute change in N divided by elapsed ns between successive selected checkpoints. Both limits are 3. Join successive candidate pairs if their totals differ by at most L times the elapsed ns. Keep candidates reached from the beginning that can also reach the end. This uses earlier and later readings.

| Run | Checkpoints | Unique using angle | Unique using angle and history | Actual pairs retained | Additional total checks for complete reconstruction |
|---|---:|---:|---:|---:|---:|
| 5 | 349 | 254 | 299 | 349 | 32 |
| 35 | 651 | 455 | 510 | 651 | 99 |
| Combined | 1,000 | 709 | 809 | 1,000 | 131 |

The rate describes changes in total count between retained observations. It is neither a limit on ion velocity nor a bound on turnover between observations. Loosening it to 4 leaves 777 unique pairs. Tightening it to 2 rules out every complete history in both runs. A different, overly restrictive rule limits the sum of absolute changes in W and P to four per ns. It leaves feasible histories for run 35 but gives three incorrect unique pairs. A nonempty fit can still exclude the truth. [History sensitivity](history.csv) includes the two definitions and adjacent limits.

### Which times need an extra reading?

For a given run, select the times only after seeing its entire sequence of angles and timestamps. With the other run’s total-change limit fixed, hold back all corresponding totals until selection is complete. A known total and exact q uniquely specify W and P. One full total or the exact odd-part symbol works at each selected time.

1. Track pairs of feasible paths that differ at every step since they diverged from a common predecessor. A divergence may also start at the beginning.
2. At the earliest time when such a pair can rejoin in the next step, or at the last step, record a witness interval and select its right endpoint. Reset the search for disagreements past this point.
3. Each witness pair agrees everywhere outside its interval. Every fixed set of total readings separating all allowed paths must therefore intersect each interval. The chosen intervals are disjoint. This gives a lower bound of 131 checks across the two runs.
4. A separate ordered-pair search verifies that the selected times leave no two distinct paths with matching totals at all selected times. For each witness interval, it also checks that even observing every total outside that interval can leave two paths. Finally, revealing the archived totals only where selected gives all 1,000 actual pairs.

The [schedule](schedule.csv) reports the start of each witness, the selected time and its revealed total. The minimum applies to this exact model and to choosing one fixed set of timestamps per recorded sequence to distinguish **all** admissible paths. It does not cover adaptive choices made after receiving totals, different questions, measurement error or live forecasting. The raw archive contains the counts needed to construct q. The saving pertains to side information stored or later retrieved, with no claim that 869 actual physical measurements could have been skipped.

## 4. Hide time samples from the event inventory

Independently, convert the 16 logged sustained contact losses into one binary flag per sampled nanosecond. One means the sample belongs to a zero-contact run lasting at least three samples. Zero includes any shorter losses omitted from the inventory. Two gaps were still open at the end. A return means some protein oxygen came back into range. Neither residue identity nor crossing a membrane follows.

Keep the two endpoints and only the chosen sampling offset at each stride. For every compatible binary history, count onsets. Dynamic programming tracks the smallest and largest count at each possible age of the current run. A three-sample minimum forbids ending a younger run and requires the last flagged run to have qualified. Compare against all completions on every seven-slot mask for verification.

For run 35 the full count is 13. Keeping the odd timestamps plus endpoints admits 10–390 runs with no duration constraint. Enforcing the inventory definition narrows that to 10–24. Keeping even timestamps instead gives 13–25. The known count lies inside every computed interval over all 34 masks of both records. These are extrema over compatible sampled flags. They give no upper bound on unrecorded changes within each nanosecond. See [time masks](time.csv).

## Replay

From this directory, use Python 3.10 or newer with assertions enabled. The scripts require only the standard library. The original [plan](PLAN.md) covers the simple masks. The odd-part encoding, cross-run temporal bounds and timestamp selection were developed during exploration. The scripts add no new phase IDs.

```sh
python3 -B check.py > verification.txt
python3 -B history.py
python3 -B schedule.py > schedule_verification.txt
sha256sum -c SHA256SUMS
```
