# Can sphere math predict how long two ions stay together?

**Phases 17159–17166.** We trained three forecasts on the earlier part of a public sodium chloride simulation and scored them on later contacts. For the main distance cutoff, **203** later contacts lasted **15.02 picoseconds (ps)** on average, measured at 10 ps intervals with a 100 ps cap. Ordinary fitting predicted **15.88 ps**, the UAD sphere predicted **16.23 ps** and the raw training average predicted **16.10 ps**. Each forecast estimates a group average at the moment a contact is detected. [Protocol committed before scoring](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/4fcd8798dad351d262097c788c0c3c157e85e238) · [Upstream simulation files](https://github.com/TRI-AMDD/htp_md/tree/4076e9baa8d2da0c9ee250bd2b75daa58d03986a/tests/test_data/nacl_water)

## What changed when we watched more often?

In a separate file from the same source, each ion has a cluster ID every picosecond. We took **224** entries detected on the 10 ps grid and followed precisely the same pairs from precisely the same starting times. We timed the first subsequent snapshot at which the two ions had different cluster IDs. Two ions may belong to the same cluster through other ions.

| How often we checked | Mean time from detection to first recorded separation, capped at 100 ps | Entries still together without a recorded break at 10 ps |
|---|---:|---:|
| Every 1 ps | 6.72 ps | 40/224 |
| Every 10 ps | 14.55 ps | 63/224 |

The difference was **7.83 ps per entry** on average. Some of it comes from waiting for the next observation. There is also a second effect. In **23 of the 224 entries**, we saw the ions in different clusters within the first 10 ps and back together by the 10 ps snapshot. In **30 of 224**, the coarse clock gave a longer capped duration than simply rounding the native exit up to the next 10 ps. Sparse observations can join separate visits into one apparently long visit. The first detection was selected on the coarse grid in both analyses, so this comparison concerns time remaining from detection. [Matched entries and clocks](../results/nacl_contacts/matched_clocks.tsv) · [Timing addendum committed before scoring](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/8ccf71e758e26ed91a579733bd8400970bc51a5a)

![Held-out shared-cluster survival across the first 50 ps. By 10 ps, 40 of 224 entries survive on the native clock and 63 on the coarse clock.](../results/nacl_contacts/cluster_survival.png)

## How did the forecasts compare?

For each distance rule we followed sodium and chloride by atom ID across the periodic box. The primary cutoff of 3.48 Å is the distance the source team used when computing aggregates. A direct Na–Cl contact here requires that particular Na and Cl to be within the cutoff. Under the two-snapshot rule, one observation outside followed by a return counts as a continuing episode. All methods received exactly the same earlier entries. The sphere fits the angle arcsin √p of the observed survival fraction p. Ordinary fitting uses p directly. The empirical forecast uses the earlier fractions at each horizon. [Source simulator input](https://github.com/TRI-AMDD/htp_md/blob/4076e9baa8d2da0c9ee250bd2b75daa58d03986a/tests/test_data/nacl_water/in.lmp) · [Model equations and reproduction](../reproducibility/nacl_contacts/README.md)

| Phase | Rule for first recorded separation | Training / test entries | Later mean, ps | Absolute error, ordinary / sphere / empirical, ps |
|---|---|---:|---:|---:|
| 17159 | 3.48 Å, one outside snapshot | 328 / 203 | 15.02 | 0.85 / 1.21 / 1.07 |
| 17160 | 3.48 Å, two outside snapshots | 304 / 191 | 15.45 | 1.86 / 2.66 / 2.38 |
| 17161 | 3.20 Å, one outside snapshot | 304 / 195 | 14.56 | 1.10 / 1.17 / 1.23 |
| 17162 | 3.20 Å, two outside snapshots | 281 / 183 | 14.97 | 2.12 / 2.72 / 2.57 |
| 17163 | 4.00 Å, one outside snapshot | 416 / 260 | 14.54 | 0.62 / 1.35 / 1.06 |
| 17164 | 4.00 Å, two outside snapshots | 382 / 240 | 15.67 | 0.95 / 2.24 / 1.77 |
| 17165 | Different cluster IDs, checked every 1 ps | 364 / 224 | 6.72 | 0.86 / 1.35 / 1.12 |
| 17166 | Different cluster IDs, checked every 10 ps | 364 / 224 | 14.55 | 1.01 / 1.48 / 1.30 |

Ordinary fitting had the smallest error in the held-out mean in all eight comparisons. These tests reuse data and cutoffs. Their rankings changed across smaller blocks. For example, the sphere was closest in the first of the four primary test blocks, where the observed mean was 16.61 ps. In the other three blocks ordinary fitting was closer. Among the 86 primary test entries whose particular Na–Cl pair never came within the cutoff during training, the observed mean was 14.77 ps. Mean errors were 1.11 ps ordinary and 1.46 ps sphere. [All block and novel-pair results](../results/nacl_contacts/scores.tsv)

We also evaluated the whole survival curve by averaging the squared probability error at ten horizons in the main test. The empirical, ordinary and sphere Brier scores were **0.03869**, **0.03871** and **0.03891**, respectively. Changing the scoring target changes which method comes closest. No method here predicted how long each particular pair would last from its own motion or surroundings. [Observed survival counts and forecasts](../results/nacl_contacts/survival.tsv)

## What was verified?

The two upstream files cover different simulation steps. Coordinates run from 0 to 2,000,000, and aggregate labels run from 4,000,000 to 6,000,000. They have **zero common timestamps**. We did not match them by row number. Two independent periodic distance calculations agreed for all **241,200** pair–cutoff–frame checks. An alternate extraction rebuilt all **4,463** stored entry records across the eight phases and both time partitions. That count includes repeated observations under different definitions. [File and geometry audit](../results/nacl_contacts/coordinate_audit.tsv) · [Episode records](../results/nacl_contacts/episodes.tsv) · [64 perspective questions, including Can](../results/nacl_contacts/questions.tsv)

The [previous phase series](KINETICS_VISIBILITY_16159_17158.md) recovered known lifetimes generated by magnesium sulfate rate models. Here the reference is the later part of an independently produced sodium chloride simulation at 350 K. It supplies snapshot-level reference times for this system. Generalization to experimental magnesium sulfate, ion pumps and human experience remains untested.
