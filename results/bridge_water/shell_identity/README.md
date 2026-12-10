# Can matching sodium–water snapshots hide an exchange?

**Phases 55,203–55,204 · December 10, 2026**

In four archived simulations of sodium chloride in water, the number of nearby waters often stayed the same at two snapshots even though their identities differed. Even when every identity matched at both ends, intermediate snapshots often showed an original molecule outside the shell.

## 55,203 · Which five-ps windows end with equal counts but different waters?

Phase 46,183 tracked individual waters leaving an ion bridge. Tracking every water around a sodium ion opened a different question. We followed 13 sodium ions per simulation and split each 100-picosecond trajectory into 20 five-picosecond windows per ion. The shell includes each water whose oxygen lies within 0.32 nm of that sodium, using periodic distances. All 1,040 windows started with at least one water. In **352 of 591 equal-count windows (59.6%)**, at least one water identity differed at the end. The remaining 239 had identical sets of water identities at both ends.

## 55,204 · Even with identical endpoint sets, did an original water leave in between?

The 239 matching sets from phase 55,203 opened this branch. In **132 of 239 windows (55.2%)**, an original water was outside the shell at an intermediate snapshot and was back at the end. Requiring that the same water be outside at two consecutive snapshots reduced this to **60 of 239 (25.1%)**. The saved frames are 0.25 ps apart. The result measures crossings of a defined distance in saved frames. Exact exit and return times and movement between frames remain unresolved.

| Simulation seed | Eligible windows | Equal count | Equal count, identities changed | Same identities | Away ≥1 frame, back | Away ≥2 consecutive frames, back |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 33173 | 260 | 137 | 83 | 54 | 30 | 14 |
| 33923 | 260 | 163 | 91 | 72 | 35 | 14 |
| 34673 | 260 | 149 | 92 | 57 | 34 | 18 |
| 35423 | 260 | 142 | 86 | 56 | 33 | 14 |
| Total | 1,040 | 591 | 352 | 239 | 132 | 60 |

## Eight perspectives on each question

| Perspective | 55,203 · Same number | 55,204 · Same identities |
| --- | --- | --- |
| Who | Follow each of 13 sodium ions in each of four simulations. | Track each original water by its oxygen atom ID. |
| What | Compare shell counts and water IDs at two snapshots. | Look for the same original water leaving and returning. |
| Where | Define the shell by a periodic Na–O distance of at most 0.32 nm. | Use the same boundary at every intermediate snapshot. |
| Why | Quantify how often counting alone misses replacement. | Quantify how often two full snapshots miss a departure. |
| When | Compare the start and end of each five-ps window. | Inspect the 19 intermediate snapshots spaced 0.25 ps apart. |
| How | Test exact set equality when the endpoint counts match. | Count one observed absence and two consecutive absences separately. |
| If | Equal endpoint sets qualify for phase 55,204. | A two-frame absence must involve the same water at both frames. |
| Can | Can another distance cutoff reproduce the frequency? | Can finer sampling resolve shorter excursions? |

The four runs share a model, follow the same ions repeatedly and use adjoining windows. The pooled counts are descriptive. These are trajectories in near-3-molal aqueous NaCl. A test in acetonitrile with controlled water content and other cations needs its own chemically appropriate measurements or validated trajectories. The archive contains no paired sensory or neural observations.

The direct UAD sphere chart encodes the equal-count and identical-set fractions over all eligible windows, then the two absence fractions over identical-set windows. Per-seed and pooled inverse checks recovered all pairs to within 1e−12. Individual water IDs are required to tell which molecule moved. [Numeric results and coordinates](scores.json) · [Protocol and independent replay](../../../reproducibility/repeats_and_shells/README.md) · [Trajectory checksums](../../../reproducibility/bridge_water/trajectories.sha256)
