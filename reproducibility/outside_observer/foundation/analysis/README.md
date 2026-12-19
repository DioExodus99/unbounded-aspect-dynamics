# A calculation from the outside

## 1. Ask for a physical property before choosing coordinates

Let h be a physically specified history of hidden states and flows. Let d contain the readings, with allowed error sets E. Call the chosen model M, including any constraints on its inputs and changes over time. An outside observer can report

    C(d,M) = {h in M | the simulated readings of h differ from d within E}
    O(f | d,M) = {f(h) | h in C(d,M)}

This extends [phase 19172](https://github.com/DioExodus99/unbounded-aspect-dynamics/blob/main/notes/DEFINITIVE_ANSWERS_19172.md) to trajectories and measurement choice. It uses established ideas from observability and set estimation. Empty means the data and premises conflict. One member means a unique answer within the model. Multiple members call for a set, a range or two contrasting witnesses. For a disconnected set the extremes alone can be misleading. A singleton can be wrong when the model excludes the true state.

The rule also tells us how to select a reading. For two histories giving distinct answers, look for a measurement whose predicted ranges are disjoint. If a calibrated readout m has hard error e, a difference strictly larger than 2e separates that pair. For guaranteed resolution, check every pair that gives different target answers. For continuous quantities, specify a desired resolution. No transform of the original data can distinguish identical records.

A known initial inventory and the full net flows fix the change of inventory through time. With unmeasured initial quantities they give changes but leave offsets open. Thus a record can determine a physical property of a trajectory while leaving its internal rates unresolved. The project’s [original sphere](https://github.com/DioExodus99/unbounded-aspect-dynamics/blob/main/notes/PHASE_1353_SPHERICAL_DNE.md) is reversible on its finite input pairs. Normalizing counts or energies before encoding the pair can discard information. This distinction matters in [the contact test](../empirical/README.md).

## 2. Which measurements are independent?

In the [two-ion model](../energy/README.md) take x = (p,u,v). The rates in fmol/s are complete forward cycles, inward sodium leak and outward potassium leak. Write net outward sodium a = 3p − u and net inward potassium b = 2p − v. For any compatible a,b, the feasible states are exactly

    (p, 3p−a, 2p−b),  p ≥ max(0, a/3, b/2).

This assumes downhill leak directions, forward energetics, no upper limit on activity in the equations and no extra pathways. It describes ideal mean fluxes at fixed conditions. It does not imply unbounded physical capacity. With time-dependent rates an arbitrary extra nonnegative circulation λ(t) adds λ to p, 3λ to u and 2λ to v at each time. It preserves the entire net history until some additional constraint ties the rates together.

For a linear property f = A p + B u + C v write D = A + 3B + 2C. Substitution gives

    f = D p − B a − C b.

Therefore D = 0 is necessary and sufficient for a unique f on this free ray. If D is zero, return −B a − C b. Otherwise changing p changes f. More generally a differentiable scalar is constant along the ray if its directional derivative along (1,3,2) vanishes everywhere on that ray. This is linear algebra and calculus applied to the pump, with all coefficients expressed in consistent units.

Net outward current is proportional to a−b, so its D is zero. Net electrochemical power dN a + dK b is also determined when the driving energies are known. ATP input 50p at setting 9140 has D = 50. It changes even with exactly fixed net flows. The example in [power.csv](../energy/power.csv) gives 127.19 pW of net transport and 400 or 650 pW of chemical input. Even total ATP use can be ambiguous if it includes an unknown amount used elsewhere.

For a prospective new reading m = A p + B u + C v with D nonzero, the inverse and a worst-case error bound are

    p = (m + B a + C b)/D
    |error in p| ≤ (e_m + |B|e_a + |C|e_b)/|D|.

This bound assumes calibrated coefficients, hard error limits and no omitted contributors. D near zero magnifies errors in these units. A separately measured sodium leak u = 15 ± 0.3 with exact a = 9 gives 7.9–8.1 fmol/s. This is a hypothetical measurement specification. Inferring u from an assumed p and reusing it would be circular.

[query.py](query.py) enumerates all 729 coefficient triples from −4 to 4 for algebraic verification. It finds 27 invariant linear forms including zero and 702 sensitive forms. The fractions depend on the coefficient list. For a custom query, e.g. net positive outward charge in molar units, run `python3 analysis/query.py --query 1 -1 1 --net 9 4` from the study root. Coefficients are for p, u, v in that order. The response to one additional unit of the hidden circulation is D.

## 3. When different physical conditions can substitute for a new sensor

This second proposed model posits that passive rates are proportional to the signed downhill free-energy drops dN and dK, with nonnegative constants gN and gK shared across conditions. They are proportionality coefficients in (fmol/s)/(kJ/mol). Constant coefficients are a strong assumption. They are not established for the actual preparation. Each condition can have a different pump rate p_j.

    a_j = 3p_j − gN dN_j
    b_j = 2p_j − gK dK_j
    3b_j − 2a_j = 2gN dN_j − 3gK dK_j

The last row removes the hidden pump. Two conditions identify both coefficients if their rows (2dN,−3dK) are linearly independent. With fixed concentration ratios and temperature, dN + dK is constant. When the sum is positive and voltage changes, the determinant is nonzero. Recover p_j from either species. At the third setting, use just a_3 to predict b_3. A wrong prediction rejects at least one premise when discrepancies exceed the allowed errors. A match cannot exclude every alternative.

Forces come from the project’s [energy table](../inputs/energy.tsv). The flows in [recovery.csv](../results/recovery.csv) are generated here. The coefficients are set by u = 15, v = 12 at phase 9140. The imposed p values for 9140, 9152 and 9164 are 8, 7 and 9.25 fmol/s. The third potassium prediction is −14.7131 fmol/s in the inward convention. The minus sign means net movement outward. Adding one to that final observation makes the exact model inconsistent. Allowing just 2% variation can make the altered record compatible. See [the mismatch tests](../results/one_wrong.csv).

There is a precise rival. Increase each p by five, add 15 and 10 to the two leaks, and let their effective coefficients change across conditions. All six readings stay fixed. The smallest symmetric tolerances around freely chosen positive constants fitting those particular alternative coefficients are 9.40% and 16.98%. For a positive list the best center is the midpoint of its minimum and maximum, so the minimum relative radius is the range divided by their sum. This quantifies that specific rival. Smaller changes can be concealed at smaller tolerances.

[drive.py](drive.py) solves linear programs for both extrema of p_1. The quantities p_j,u_j,v_j,gN,gK are nonnegative. Each measured flux can deviate by an absolute amount e. For each species constrain its leak between (1−ρ)g d and (1+ρ)g d, or omit that condition in the free model. A marker means a separate bound on the first inward sodium leak. The intervals in [bounds.csv](../results/bounds.csv) are hard compatibility sets under those assumptions, with no sampling probabilities. The [endpoints](../results/endpoints.csv) store solutions witnessing finite bounds. Their coefficients in the free model have no interpretation. At e = 0.1 with 5% variation the feasible range is 7.032–9.270 fmol/s. The independent leak bound reduces it to 7.867–8.133.

Across all 438 admissible two-voltage comparisons with shared chemical ratios, temperature and energy supply, the same inversion recovered the planted rates under the exact law. For this check gN=1.2, gK=2.1, p=(8,7). For each pair [pairs.csv](../results/pairs.csv) reports the maximum error of the linear inverse ignoring positivity constraints when the four observed net fluxes can each vary by 0.1 fmol/s. All 7,008 corners were evaluated. This is a consistency check on generated data and the equations. It is not external biological validation.

## 4. Reconstructing histories without inventing intermediate observations

[paths.py](paths.py) independently counts every allowed path through the archived angle sequence using integer dynamic programming. At each checkpoint, each possible total N has as many feasible prefixes as the sum of the counts of all compatible predecessors. Backward counts give the number of suffixes. The product counts complete histories through that total. With exact q an allowed total fixes the pair. This script uses rational reconstruction with denominator at most 50 from the DNE angle and separately verifies the resulting fraction against raw counts.

At cap 12 and a maximum absolute difference of 3 times elapsed nanoseconds between recorded totals, the two runs have 465,813,504,000 and 999,623,902,172,171,179,482,560,109,477,888,000,000 compatible histories. An index into their full Cartesian product would need 169 bits in the worst case for fixed-length lossless coding given the angles, times and rule. This is an information requirement for an ideal encoder already knowing the true history. It differs from the practical local question of when to obtain another reading.

- **Retrospective.** The complete angle sequences are available. The [schedule](../empirical/schedule.csv) is constructed before revealing the totals for the target run. The independent algorithm confirms a single compatible history after revealing those 131 totals. It also checks 131 mutually disjoint intervals with at least two paths sharing the same exterior per interval. Each interval needs a check for guaranteed recovery over all compatible paths with a fixed choice of times. Thus 131 is minimal under that criterion. Training the rate on the other run used its full counts, so this is a conditional reconstruction budget, not a total data collection cost.
- **Immediate.** At each timestamp, use the exact preceding total and current angle. If more than one total is possible, query the present total and continue. That took 39 and 107 checks, respectively. The 146 count applies to this rule on the two records. It is not a general lower bound. The code uses later rows only for evaluation in this comparison. Both versions use a bound learned from another completed run.
- **Stress.** [noise.py](noise.py) freezes the original 131 timestamps. With a ±0.01 compatibility radius on the archived fractions and no random noise injected, 875 pairs remain unique. With radius ±0.02 the count is 263. The exact totals are supplied at the 131 timestamps only. [Full stress results](../results/schedule_stress.csv) count unique pairs. The separate [masked table](../empirical/masked.csv) counts unique protein counts. For example at ±0.01, 392 pairs but 404 protein counts are unique from the fraction alone. A finite cap and the temporal rule are assumed. Changing them can alter even exact recovery.

The [checkpoint table](../results/timeline.csv) records every decision. Run 5 at 97 ns illustrates the difference between retrospective reconstruction and immediate inference. The fraction 1/4 permits totals 1, 5 or 9. At 96 ns the total is 4, leaving 1 or 5. At 98 ns it is 5, which rules out 1 under the rate limit. The inferred middle pair is one water oxygen and four protein oxygens.

## 5. Apply the same test to perceived location

In the earlier simulated salt task, the observable score W = S + U combines a possible location effect S with reporting bias U. A candidate second score M = αS + βU gives S = (M−βW)/(α−β) only if the calibrated coefficients differ. Repeating W or recording 2W contributes no information about S by itself. The two earlier examples (0,5) and (10,−5) differ by 10|α−β| on the second score. With exact W and a hard error of one unit on M, the ranges are disjoint only when |α−β| > 0.2. At equality they touch. See [illustrations](../results/taste_link.csv). The error column gives the bound for the raw inverse before clipping to the physical or illustrative range.

Those gains describe a proposed measurement requirement. No sensor has been validated with that interpretation. A pump flux, a brain signal, or another answer cannot be assigned those coefficients just because it covaries with reports. A directly observed physical property does not, by itself, identify a first-person experience.
