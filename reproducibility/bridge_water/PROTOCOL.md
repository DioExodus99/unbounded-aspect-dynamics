# Does a water shared by sodium and chloride leave sodium sooner?

## Fixed design for phases 33173–36172

Primary comparison: in four newly seeded simulations of near-3 mol/kg NaCl at 298.15 K and 1 bar, start with a sodium whose nearest chloride is 0.40–0.60 nm away (inclusive). Among waters within 0.32 nm of that sodium, mark waters whose oxygen is within 0.36 nm of that chloride. At 10 ps, compare absence of those tagged waters from sodium's shell with absence of the other original waters at the same ion and origin. Give every eligible ion-origin equal weight. Predict a higher absence fraction in the shared group. This is an origin-conditioned endpoint probability, which can include intervening returns. It does not estimate a continuous residence time.

For each box, initialize a cubic periodic template at 267 solvent sites. Replace 26 waters with 13 NaCl pairs. There are 241 remaining waters, giving 13/(241 × 0.01801528) mol/kg. Use amber14 TIP3P/ion parameters, PME, rigid waters, 2 fs steps, 1/ps Langevin friction and isotropic Monte Carlo volume proposals every 25 steps. Minimize, warm up for 60 ps and score the next 100 ps at a 0.25 ps cadence. Seeds and software settings are in simulate.py. This short design has shared force-field and initial-template assumptions. Pressure and temperature are ensemble targets. Neither equilibration of ion-pair lifetimes nor transfer to another force field is assumed.

## Questions, controls and denominators

Use a 1 ps grid of origins with complete follow-up. For each origin and sodium, fix the nearest chloride at the start for group assignment. Exclude ion-origins without both an eligible bridge and an eligible control. Multiple bridges can qualify. A control is inside the sodium shell and outside the focal chloride radius. In the directional variant discard waters inside both shells unless at least one O–H···Cl angle at H is at least 140 degrees. A control can approach a different chloride. Use minimum-image displacements under each stored frame's box.

Cross three Na–O radii (0.30, 0.32, 0.34 nm), four Cl–O radii (0.34, 0.36, 0.38, 0.40 nm), two bridge rules (overlap, directional), five horizons (2, 5, 10, 20, 40 ps), and five events in the order below. Each of the resulting 600 settings has five questions. The phase order is the Cartesian product in that order, with node varying fastest. One check per simulation seed per phase. The matched archived 1.12 mol/kg series is a separate historical comparison using the primary setting only. Its pressure ensemble and temperature differ, so it cannot identify a concentration effect.

1. Endpoint exit: the tagged water is outside the Na radius at the horizon.
2. Any exit: outside at any sampled time after origin through the endpoint.
3. Sustained exit: five consecutive snapshots beyond the Na radius plus 0.02 nm, spanning at least 1 ps.
4. Replacement: endpoint exit with at least one endpoint water that was outside the Na shell at the origin.
5. Return: inside at the endpoint with a sampled exit in between.

Five nodes per setting:

- Raw: is the equally ion-origin weighted event fraction higher for shared waters?
- Radius-matched: does that direction persist within starting Na–O distance bins of width 0.01 nm? Keep bins containing both groups, average eligible bin differences equally within ion-origin and then average ion-origins equally.
- Spaced: does the direction persist when origins are integer multiples of the horizon? Adjacent windows can share an endpoint.
- Forecast: do separate ordinary bridge and control probabilities lower Brier loss on an entire held-out seed compared with a single ordinary probability? Fit on the other three seeds, equal weight per seed, ion-origin and group. The reference probability is the mean of the two trained group probabilities.
- Sphere forecast: for the same split, does square-root sphere pooling lower Brier loss relative to ordinary separate probabilities? For each group use normalized vector sum of (√p,√(1−p)) across training seeds, then square the first coordinate. Risk is ½ the sum of each group's expected binary Brier loss under the observed held-out rates.

For a check require at least eight eligible ion-origins, including for each training seed in a forecast. A difference exceeding 1e–12 supports the stated direction, a difference below −1e–12 opposes it, and differences between are ties. Report four signs, support, per-seed differences, mean rates for each group and UAD sphere coordinates. Unavailable checks stay missing. This cutoff is descriptive and does not establish statistical significance. A phase gets a four-run direction only when all four are supported and agree. Results across related settings and overlapping molecular observations are dependent.

## UAD relations and biological interpretation

For each observed DNE pair [a | b] use the established chart X=2a/D, Y=2b/D, Z=(a²+b²−1)/D, D=1+a²+b². Here a and b are probabilities on a 0–1 scale. Store both readings and their sphere coordinates. On this chart a>b iff X>Y. This map is distinct from the square-root probability sphere used to average forecasts. Keep all eight perspectives, Who, What, Where, Why, When, How, If and Can, for each phase.

These are molecular trajectories in liquid water. No neuron, taste rating or first-person report is in a trajectory. For a later paired sensory study, collect a blinded fixed-concentration reference at regular intervals, standardize rinse and timing, record preceding dose and trial order, and counterbalance rest placement. Analyze the measured physical signal against trial-level ratings beyond concentration, order, prior exposure and participant effects. Keep physical measurements, ratings and model-derived molecule identities as separate columns. A link to neural activity would additionally require a measurement in the same experimental unit under appropriate temporal alignment.
