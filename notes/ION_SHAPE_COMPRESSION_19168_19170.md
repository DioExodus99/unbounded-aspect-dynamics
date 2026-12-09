# What can we compress without losing the answer?

Phases 19168–19170 produced a reversible archive of the prior public results, a smaller ion trajectory, and a way to follow water exchanging places around a named sodium–chloride pair. The raw records can be restored for new questions. A smaller table suffices for one tested forecast. The grid benchmark then uses repeating structure to solve two million coupled equations at a time.

## Phase 19168 · Measure the shape the data actually contain

The salt-water simulation represents sodium as a single site with a rotationally symmetric pair interaction. There are no atom-within-ion or electron-density coordinates. An isolated sodium cation has a closed-shell ground state. Around a dissolved sodium, the water positions supply a measurable, time-dependent geometry. By contrast, polyatomic ions have internal bond directions. We applied the same directional calculation to deposited ideal geometry templates for nitrate and ammonium. [Simulation input](https://github.com/TRI-AMDD/htp_md/tree/4076e9baa8d2da0c9ee250bd2b75daa58d03986a/tests/test_data/nacl_water) · [NIST sodium](https://physics.nist.gov/PhysRefData/Handbook/Tables/sodiumtable1.htm) · [Experimental aqueous sodium hydration](https://doi.org/10.1063/1.4975608) · [Nitrate](https://www.rcsb.org/ligand/NO3) · [Ammonium](https://www.rcsb.org/ligand/NH4)

![Nitrate and ammonium bond directions alongside six water oxygen directions around a sodium](../results/ion_shape/shapes.png)

The purple arrow in the third panel points to the named chloride. Thin lines locate water oxygens relative to sodium. These lines are not a measurement of a covalent bond. The salts in the first two panels are static dictionary templates, displayed for a geometry check. The third panel is a recorded sodium environment from frame 144.

For unit directions $u_i$ from a central atom, $Q=\sum_i u_i u_i^T/n$ summarizes their angular spread. Nitrate's three O–N–O angles averaged 120.00°, and one eigenvalue of $Q$ was below 0.000001, as expected for nearly coplanar sites. The ammonium template had four directions in three dimensions. Its six H–N–H angles averaged 109.42° with a 98.25°–112.22° range. Those individual angles describe this coordinate template. An ideal regular tetrahedron has six angles of about 109.47°. [Intrinsic geometry measurements](../results/ion_shape/intrinsic.tsv)

For each sodium, we measured water count and mean radius, then added angular spread and two measurements of how waters faced the chloride. On the same 500 checkpoints as before, lower Brier error is better. At the prespecified 3.2 Å radius the published sphere forecast scored 0.08411, the added water counts and radii scored 0.08402, and adding full shell geometry scored 0.08420. The shape-minus-radial difference was +0.000175 with a conditional eight-time-block interval of −0.000461 to +0.000804. The direct and sphere-decoded directional inputs gave the same forecasts to numerical precision. A fixed model was also evaluated at 3.0 and 3.4 Å. [All scores](../results/ion_shape/scores.tsv) · [Intervals](../results/ion_shape/intervals.tsv) · [Phase 19168 protocol](../reproducibility/ion_shape/PROTOCOL.md)

## Phase 19169 · Use identities to read what a snapshot hides

Fix one sodium and the chloride nearest to it at forecast time. At each of two snapshots 10 ps apart, put into a set the IDs of water oxygens within 3.2 Å of that sodium and within 60° of the direction to that same chloride. Call the sets $A$ and $B$. Our state for the transition is

$$
s(A,B)=\bigl(|A|,\ |B|,\ \min(|A\setminus B|,\ |B\setminus A|)\bigr).
$$

The third number counts replacements beyond net change. If one water leaves and a different water enters, a sequence of counts can read “1, 1” while the state is $(1,1,1)$. If the original water stays it is $(1,1,0)$. From the state recover the common count as $\min(|A|,|B|)-s_3$. Which waters these were, and what happened between snapshots, require further information. A change of set can arise from motion of the waters, sodium, chloride, or the cone axis.

The test used the previously published 500 checkpoints. The later outcome was whether the named chloride was within 3.48 Å after 10 or 20 ps. Counts stayed equal at 218 checkpoints. At 170 of those, at least one water was replaced. The named chloride contacted the sodium at 18/170 equal-count checkpoints with replacement and 4/48 without it. These small subgroups have limited precision. Each checkpoint is drawn from one previously analyzed molecular simulation. [Counts](../results/ion_shape/exchange_counts.tsv) · [Exchange protocol](../reproducibility/ion_shape/EXCHANGE_PROTOCOL.md)

| Forecast | Primary 500 | Other 673 | All 1,173 later cases |
|---|---:|---:|---:|
| Early contact frequency | 0.08206 | 0.07757 | 0.07948 |
| Regression with earlier and present water counts | 0.08377 | 0.07717 | 0.07998 |
| Same regression with replacement | 0.08374 | 0.07717 | 0.07997 |
| Smoothed contact rate by the two counts | 0.08074 | 0.07744 | 0.07885 |
| Smoothed contact rate by counts and replacement | 0.08032 | 0.07809 | 0.07904 |

The smaller lookup forecast improved on the 500 cases and lost that advantage on the other 673. Its primary difference versus the count-only lookup was −0.00043 with a conditional interval of −0.00130 to +0.00038. A wrong-water-ID control is in the scores. All 1,173 later cases come from the same trajectory. An independent run would test whether the replacement term transfers.

**One equation can score all the cases in a state.** If $n_s$ trials share a forecast $p_s$ and $h_s$ ended in contact, their total squared probability error is

$$
\mathrm{Brier}=\frac{1}{N}\sum_s\left[h_s(1-p_s)^2+(n_s-h_s)p_s^2\right].
$$

The 1,798 training cases reduced to 27 observed states. We generated the primary 500-case exchange-lookup score from 27 state rows and reproduced the individual-case calculation within $10^{-14}$. This is an exact summary for this particular score. It discards chronology, which is needed for time-block intervals. [State counts and probabilities](../results/ion_shape/exchange_states.tsv) · [Case-level data at all cutoffs](../results/ion_shape/cases.tsv.gz)

## Phase 19170 · Compress the files and solve millions of linked equations

| What was packed | Original file bytes | Compressed bytes | Space saved | Verification |
|---|---:|---:|---:|---|
| All 735 files tracked in the public results folder through phase 19167 | 22,556,228 | 10,346,696 | 54.13% | Every restored file matched its original Git blob |
| Original salt-water simulation trajectory | 7,701,010 | 1,325,136 | 82.79% | Decompressed bytes matched the original SHA-256 and the original file directly |

For the trajectory, ordinary XZ at the same preset used 1,661,496 bytes. Arranging the same text fields by column, atom-row position and frame before XZ used 336,360 fewer bytes. The decoder preserves the original numeric spellings, headers, row ordering and line endings for the pinned file. The research archive contains the earlier public results, including already compressed files. Code and external source databases are outside that archive's scope. [Prior public results archive](../results/ion_shape/research_results_through_19167.tar.xz) · [Compact trajectory](../results/ion_shape/trajectory.uad.xz) · [Decoder and verification commands](../reproducibility/ion_shape/README.md)

Place the source data on a periodic $128^3$ grid. At each cell the unknown $u$ and its six neighboring values obey the same rule. Let $L$ be the unit-spacing periodic grid Laplacian with diagonal 6 and off-diagonal −1. We solved $(I+0.75L)u=b$ with one expression,

$$
u=\mathcal F^{-1}\!\left[\frac{\mathcal F b}{1+4(0.75)\sum_{d=1}^3\sin^2(\pi k_d/128)}\right].
$$

Here $k_d$ is the integer Fourier index in direction $d$, with pointwise division in frequency space. Because every cell couples to neighbors in the same way, the Fourier transform separates the equations. The denominator is positive for every mode. From the same source frame we built one input from the positive sodium and negative chloride sites, and a second input from locations of water entering and leaving the selected cones. Deposits are dimensionless event counts or nominal signed ion charges on nearest cells. The resulting fields are illustrative smoothings. The calculation uses no measured voltages and makes no consciousness prediction.

| Grid input | Nonzero input cells | Coupled equations | Largest absolute residual |
|---|---:|---:|---:|
| Ion charge signs | 40 | 2,097,152 | 6.66 × 10⁻¹⁶ |
| Water exchange | 35 | 2,097,152 | 4.44 × 10⁻¹⁶ |

We independently reapplied the local seven-point equation at every site and also compared the solver with dense linear algebra on a small grid. The same formula solved 4,194,304 scalar equations across the two inputs. Each solve takes roughly $O(N\log N)$ operations for $N$ grid cells. The compact source tables and the solver regenerate all cell values. [Sparse source cells](../results/ion_shape/field_sources.tsv) · [Numerical checks](../results/ion_shape/field_checks.json) · [Discrete Fourier eigenvalues](https://cseweb.ucsd.edu/~alchern/projects/PhDThesis/thesis.pdf)

## What could be original here?

The two-number sphere map is inverse stereographic projection. Directional moments, tracked set differences, conditional probabilities, lossless coding and Fourier solvers all have mathematical precedent. The proposed UAD method is the construction and evaluation of the sodium–chloride-specific, time-dependent water-exchange state. Its exact combination may have precedents. The experiment establishes what the state can distinguish and measures what it can predict. There is no claim of a new mathematical field, universal solver or mechanism for experience. [Stereographic formula](https://www.maths.tcd.ie/~dwilkins/Courses/MA232A/MA232A_Mich2017/StWrapper.pdf) · [Prior work on bond orientation in liquids](https://doi.org/10.1103/PhysRevB.28.784) · [Survey across the 63 MSC areas](COMPRESSION_MATH_SURVEY.md) · [Phase questions](../reproducibility/ion_shape/QUESTIONS.md)
