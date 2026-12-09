# Can the sphere forecast the duration of a contact in a held-out trajectory segment?

**Phases 17159–17164.** This prospective analysis uses the public TRI-AMDD sodium chloride molecular-dynamics trajectory at revision 4076e9baa8d2da0c9ee250bd2b75daa58d03986a. Before freezing this plan we inspected the source description, headers, atom types, box dimensions and simulator input, including its 3.48 Å aggregate cutoff. No contact lifetimes or scores had been computed. The earlier phase series fitted synthetic magnesium sulfate survival data. This follow-up tests the same probability geometry on an independently produced sodium chloride simulation.

## What counts as a contact?

Use minimum-image distances for the same identified Na and Cl in each periodic snapshot, sampled every 10 ps. A contact means distance at or below the specified cutoff. Compare these clocks in the fixed order below. Each phase is a distinct endpoint analysis on the same trajectory.

| Phase | Cutoff (Å) | Consecutive outside snapshots needed to end an episode |
|---:|---:|---:|
| 17159, primary | 3.48 | 1 |
| 17160 | 3.48 | 2 |
| 17161 | 3.20 | 1 |
| 17162 | 3.20 | 2 |
| 17163 | 4.00 | 1 |
| 17164 | 4.00 | 2 |

Date an exit to the first outside snapshot of a qualifying run. A single outside snapshot between two inside snapshots remains part of the episode under the two-snapshot rule. Require the same number of outside snapshots before a new entry. Use only entries with a full 100 ps follow-up and, when needed, one extra snapshot to confirm a gap. Ignore episodes already in progress at the start of a segment. The estimand is the mean of the snapshot-recorded contact durations capped at 100 ps. These clocks cannot detect changes between snapshots.

## Can a forecast transfer forward in time?

Fit only on frames 0–119. Skip frame 120. Test on frames 121–200 without crossing segment boundaries. Pool training episodes to estimate the survival fraction S(k) at k = 1 through 10 snapshots after entry. Fit the common candidate curve q^k for q from 0 to 1 in steps of 0.0001. Ordinary fitting minimizes the sum of squared probability differences. Spherical fitting minimizes squared differences of arcsin √S, the angle on the square-root probability sphere. The third forecast uses the unmodified training survival fractions. Give all methods identical observations and target episodes.

For all methods convert survival to the mean capped duration as 10 ps times the sum of S(0) through S(9), with S(0)=1. Primary comparison is absolute error of the predicted mean against the held-out mean for phase 17159. Also report mean Brier score over the ten horizons for all methods, horizon survival counts and the fraction still in contact after 100 ps. Assessment is descriptive because repeated episodes share ions and time. Report results in four consecutive test-entry blocks of 20 frames anchored at frame 121 and for the subset of test episodes whose ion pair never had a contact within the chosen cutoff in frames 0–119. Mark empty subsets without assigning a score. Compare the full-trajectory 3.48 Å connectivity graph with the upstream aggregate labels independently of forecasting.

Archive the code, source hashes, entry records, fits, survival counts, scores and all eight perspective questions (Who, What, Where, Why, When, How, If, Can). Also record the prior UAD reversible sphere display for the pair of dimensionless readings (predicted mean / 100 ps, predicted S(10)). The display does not enter scoring. These data concern simulated contacts in water and contain no measurement of consciousness.
