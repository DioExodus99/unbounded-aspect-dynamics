# Can the water around sodium rearrange while the average number of neighbors stays the same?

**UAD experimental proposal, 9 December 2026.** This is an independent design for liquid salt water. The numerical results below come from a reanalysis of four archived simulations. All laboratory conditions, uncertainty bounds and sample sizes are proposals. No laboratory observations have been collected for this design.

A sodium ion can average the same number of neighboring waters under two conditions even if those waters move differently or change partners at different rates. Pairing an infrared measurement of water with a structural measurement on the same preparation makes part of that distinction testable. Following one particular water out and back is a separate, more demanding question.

In public work on hydrated protons, Pines and colleagues used water clusters in liquid acetonitrile to connect spectral features to cluster structure. Aqueous sodium is a different chemical system and needs its own calibration. [Published proton-cluster study](https://doi.org/10.1021/acsphyschemau.6c00145)

## What the existing trajectories let us check today

Start with a sodium ion whose nearest chloride is more than 0.348 nm away. Mark each water oxygen within 0.32 nm. Of 5,206 water–ion–start observations, 945 included the same water inside that radius 50 ps later. We held those 945 endpoints and the 0.25 ps recording interval fixed. An excursion must take place strictly between endpoints. A sampled span of 2 ps requires nine consecutive outside frames. Motion between recorded positions is unresolved.

| Rule for counting an excursion and return | Qualifying observations out of 945 | Fraction |
|---|---:|---:|
| Any sampled position beyond 0.32 nm | 667 | 70.6% |
| Any sampled position beyond 0.36 nm | 452 | 47.8% |
| At least 2 ps of consecutive sampled positions beyond 0.32 nm | 208 | 22.0% |
| At least 2 ps of consecutive sampled positions beyond 0.36 nm | 204 | 21.6% |

Holding distance at 0.32 nm and changing the duration rule removes 459 cases. Widening the radius after imposing the 2 ps rule removes four more. The counted fraction was more sensitive to the required duration over these particular ranges. The strict fraction ranges from 10.5% to 35.2% across the four runs. Starts overlap, molecules recur, and these figures condition on endpoint retention. They cannot be used as 945 independent observations or as a rate for all waters. Different force fields, a longer simulation, a more distant chloride throughout the interval, or a different sampling cadence could change them. A stable-state definition and runs recorded faster than 0.25 ps are useful independent checks. [Nine definitions and counts by run](../results/sodium_measurement/return_definition.tsv) · [Original matched trajectories and study](MATCHED_WATER_32173_33172.md) · [Prior work on recrossing and residence definitions](https://doi.org/10.1021/jp802033r)

**UAD sphere comparison.** We estimated the strict fraction in each held-out run from the three other runs, giving each training run the same weight. Ordinary pooling averages their event probabilities. Sphere pooling represents each probability as (√p, √(1−p)), averages the vectors, normalizes to unit length and squares the first coordinate. Both estimate the same conditional frequency using the same data. The mean Brier score, weighting each test run equally, was **0.173021 ordinary** and **0.172856 sphere** (lower is better). Each method won two runs. An average difference of 0.000165 across four related simulations gives no clear preference. Neither estimator identifies which molecule leaves. This is a retrospective sensitivity comparison. [Four held-out estimates](../results/sodium_measurement/sphere_comparison.tsv)

## A laboratory experiment with a decision it can actually make

**Primary question.** Does warming a 1.00 mol/kg NaCl solution from 20 to 30 °C change its water vibrational spectrum beyond the change observed in the matched salt-free solvent? **Paired structural question.** Under those same conditions, can the lab establish that the *mean* number of water oxygens in sodium's first shell changes by less than 0.30 water per ion? Choose or revise that scientifically meaningful tolerance with the structural team before confirmation. The effect of salt versus solvent includes the counterion.

1. **Make a fresh matched block on each independent preparation day.** Prepare NaCl, KCl and a salt-free control using the same gravimetrically prepared H₂O/D₂O stock, for example 2.00 mol% added D₂O for the pilot. Match both salts at 1.00 mol/kg solvent. Split into sealed, paired 20 and 30 °C aliquots. From each condition allocate material for optical and structural measurements and retain the parent preparation ID throughout. Use fresh independent preparations across days. Blind composition codes during processing, balance run order across conditions and operators, and record the measured temperature at exposure. Collect technical replicates within each cell and average them before inference.
2. **Record the water signal by infrared spectroscopy.** Isotopic dilution creates HDO, providing an O–D stretch band to monitor. Acquire full raw transmission spectra, instrument backgrounds, matched water controls and bracketing frequency standards. In the pilot test the 2200–2800 cm⁻¹ centroid window, baseline anchors, path length, linear absorbance range and minimum signal. Freeze the choices before the confirmatory blocks. For each sample compute the centroid as the integral of wavenumber × corrected absorbance divided by the integral of corrected absorbance. Process each solvent spectrum as a sample in its own right. Save the full band and residuals so changes in width or two bands moving in opposite directions can be examined later.
3. **Measure shell structure on matched aliquots.** Use high-Q X-ray solution diffraction with calibrated instrument/solvent backgrounds and a facility experienced in recovering Na–O structure at this concentration. Pilot blinded recovery from synthetic mixtures spanning the proposed equivalence margin, using the actual noise and background covariance. Require sensitivity on known reference samples as well. Fit the Na–O partial distribution jointly with credible Na–Cl and solvent contributions. Calculate coordination as the integral of 4πr²ρₒg(Na–O) to a shared, pilot-locked first minimum, using measured oxygen number density for each sample. Repeat across plausible backgrounds, fit models and cutoffs. Publish Na–O peak position, width and contact-pair sensitivity alongside the mean. If fits that describe the data equally well cross the equivalence margin, report the structure as unresolved. An independent specialist Na-edge measurement can help if its concentration and cell constraints permit it. A published diffraction estimate of 5.5 ± 0.3 waters per Na supplies a reference under the authors' conditions. Its uncertainty does not determine the precision here. [Galib et al., aqueous Na⁺ structure](https://doi.org/10.1063/1.4975608)
4. **Add dynamics if the pilot supports it.** On matched aliquots collect polarization-resolved femtosecond infrared decays. Obtain instrument response, population lifetime, parallel and perpendicular signals, and a pump-fluence series. Prespecify the usable time window and fit alternatives. Anisotropy measures how the O–D bond reorients. Cation, anion and bulk waters can all contribute. A change in this decay alongside stable coordination would be evidence that motion changed at similar mean occupancy. [van der Post and Bakker, water reorientation in alkali halides](https://doi.org/10.1039/C2CP23882A)
5. **Set a separate test for exchange.** Only attempt a bound-to-bulk exchange estimate if two populations acquire distinguishable, independently assigned vibrational signatures. In a 2D infrared pilot, fit reciprocal cross-peak growth over several waiting times, accounting for vibrational lifetime, spectral diffusion, energy transfer and heating. Test whether an exchange model predicts held-out spectra better than physically plausible no-exchange alternatives. Stop at an ensemble exchange estimate if justified. Recovering the identity of a particular water that leaves and returns after 50 ps still requires an identity-sensitive measurement. A 50 ps return in simulation cannot be inferred by extrapolating beyond a shorter vibrational lifetime.

The KCl arm shares chloride and allows a secondary sodium-versus-potassium contrast. If it looks cation-dependent, a separate balanced NaCl/KCl/NaBr/KBr comparison can test whether the effect changes with counterion. Run the first pilot with two temperatures, then set aside a separate dataset for any added concentration series or intermediate temperatures. Similar coordination averages can conceal different occupancy distributions, geometry or ion pairing. In simulations retain complete coordination histograms, nearby chloride distances, angular distributions, incoming/outgoing water IDs and departure/arrival times to inspect those alternatives. These microscopic quantities are model outputs.

## Precision and decisions before unblinding

For each preparation day, take the NaCl centroid change from 20 to 30 °C and subtract the same change in salt-free matched solvent. Call this daily contrast D, in cm⁻¹. The primary estimate is the mean of the independent D values. With approximately normal independent day contrasts, its two-sided 95% random half-width is t(0.975, n−1) × s(D) / √n. Inspect day effects, instrument changeovers and outliers. Keep the paired analysis and report a prespecified robust sensitivity check. Independent days set the sample size. Repeated scans estimate repeatability.

| Independent confirmatory days | Assumed SD of daily D | Random 95% half-width | With assumed residual bias bound | Power for true +1 cm⁻¹, zero bias, ordinary two-sided test |
|---:|---:|---:|---:|---:|
| 12 | 1.50 cm⁻¹ | ±0.95 cm⁻¹ | ±1.30 cm⁻¹ | 56% |
| 24 | 1.50 cm⁻¹ | ±0.63 cm⁻¹ | ±0.98 cm⁻¹ | 88% |
| 24 | 3.00 cm⁻¹ | ±1.27 cm⁻¹ | ±1.62 cm⁻¹ | 35% |

For planning only, the residual uncertainty bound in the **whole contrast** is 0.35 cm⁻¹. Illustrative components are residual temperature mismatch (0.10 °C × 0.80 cm⁻¹/°C = 0.08), concentration mismatch (0.005 mol/kg × 4.0 cm⁻¹ per mol/kg = 0.02), frequency calibration (0.15) and baseline choice (0.10). Add their absolute bounds conservatively to the random interval. They are not measured instrument specifications. If tolerances apply to individual cells, first propagate each through the four signed measurements with their shared calibrations. Measure slopes with matrix-matched bracketing preparations. Test for carryover, isotope mismatch and unmodeled biases. Add their bounds or report that accuracy remains unknown. Bias need not fall with sample size. The power column applies to the ordinary zero-bias test only. [Full planning grid for 6–32 days](../results/sodium_measurement/precision.tsv)

Run six independent pilot days where feasible. Use them to estimate the variation, verify bias bounds and choose a fixed confirmation size for a target precision. For example, a guarded 95% half-width under 1 cm⁻¹ is plausible at 24 days if the daily SD is 1.50 cm⁻¹ and the residual bound holds. The same target fails at 24 days if the daily SD doubles. Use fresh days for confirmation and record missing blocks and reasons. Freeze primary analysis rules, panel of secondary outcomes and the required instrument performance before opening blinded labels. Report secondary outcomes as exploratory unless their inference and multiplicity controls were prespecified.

For structural equivalence, take the paired daily difference in Na–O coordination, NaCl at 30 minus 20 °C. The guarded two-sided 90% interval must fall wholly between −0.30 and +0.30 water/Na for an equivalence claim (two one-sided tests at 5%, plus residual-bias allowance). For example, with 12 days, SD 0.35 water/Na and a bounded structure-model bias of 0.07 water/Na, the half-width is 0.251. A mean change of +0.02 would pass, while +0.10 would be unresolved. Use realistic paired uncertainty from the facility, including systematic model dependence. Report the individual intervals even if the joint result is inconclusive.

| What the instruments show | Defensible conclusion |
|---|---|
| Guarded spectral interval excludes zero and coordination passes equivalence | Water's vibrational response changed while the mean Na–O count stayed within the prespecified tolerance. Reorientation data, counterion controls and geometric observables help distinguish mechanisms. |
| Clear spectral change and a coordination change beyond the tolerance | Both changed. This comparison alone cannot assign the spectral change to one cause. |
| Clear spectral change but coordination interval overlaps an equivalence boundary | The optical change is measurable and the structural mechanism remains open. |
| Spectral interval includes zero | State the range of shifts compatible with the precision. A centroid can also conceal compensating changes in the band shape. |
| Dynamics change with equivalent mean coordination | Water motion can differ at similar average occupancy under the tested conditions. A residence-time claim still needs the exchange-specific measurement. |

## What else to record while the sample is in the instrument

Use one row per acquisition in the [recording sheet](../reproducibility/sodium_measurement/acquisition_log.csv). Link time-series, spectra, fit files and calibration records to those IDs. Keep original and repeated scans, lock exclusion criteria in the pilot, and record decisions before unblinding.

| Possible surprise | Evidence to retain | How it might change the interpretation |
|---|---|---|
| The probe reports 30 °C while the sample is still warming | Time-stamped sample temperature, calibration ID, equilibration time, order and heating/cooling direction | Drift or thermal hysteresis can create a salt-by-temperature contrast. |
| Evaporation or isotope-stock mismatch changes the band | Salt, solvent and sealed-cell masses, pre/post mass, stock/lot, isotope fraction, preparation time and density | Reconstruct molality and isotope differences. Peaks can move or change relative intensity with composition. |
| A bubble, cell film, saturation or sample carryover creates an apparent shift | Cell/path ID, blank before/after, standard residual, background, cell image or note, scan order and raw transmission | Refit with frozen rules, compare repeats and retain the failed scan. |
| Extra chloride approaches Na, or alternate shell models fit equally well | Q range, exposure/order, empty cell, solvent background, Na–Cl contact term, density, cutoff, covariance and alternative fits | Test whether the apparent Na–O change survives equally adequate fits. |
| Laser heating, energy transfer or spectral diffusion resembles exchange | Delay zero, polarization, fluence series, population lifetime, cross peaks, residuals and replicate traces | Restrict inference to identifiable dynamics over the usable signal lifetime. |
| A day, operator, lot or instrument produces all the effect | Blinded codes, timestamps, lot, calibration session, raw-file identifiers and diagnosed deviations | Show individual day contrasts and sensitivity to instrument/lot changes. |
| A water barely crosses the chosen shell boundary | Water and ion IDs, distance trace, closest chloride, output interval, time outside and return, replacement IDs | Count brief crossings and sustained excursions separately. Preserve trajectories for alternative definitions. |

## The question tree

| Question | Answer for this design |
|---|---|
| Who or what is followed? | A sodium–water ID pair in simulation, and an independently prepared solution in the laboratory. |
| What can change independently? | Mean water count, water orientation, spectral shape and exchange kinetics. |
| Where is the boundary? | The simulation uses two explicit radii. In diffraction the boundary is a calibrated first minimum with sensitivity analysis. |
| Why can one reading mislead? | A mean count can stay constant as waters swap. A vibrational band can shift when solvent, anion or temperature changes. |
| When is an exit counted? | After the chosen consecutive outside samples. Publish the full threshold grid. |
| How is an artifact diagnosed? | Use matched controls, bracketing standards, paired instruments and retained raw records. |
| If two measurements disagree? | Report their separate intervals, then inspect the recorded confounders and model alternatives. |
| Can the method identify one returning water? | The coordinate trajectories can at sampled times. The proposed ensemble optical and diffraction measurements cannot on their own. |

For an algebraic example, a two-state site with equal entry and exit rates has occupancy ½. Rates of 0.02 and 0.10 ps⁻¹ in two separate systems give the same occupancy but mean occupied dwell times of 50 and 10 ps, respectively. These are illustrative rates. Measuring only equilibrium occupancy cannot choose between those two systems.

[Replay script](../reproducibility/sodium_measurement/plan_checks.py) · [Trajectory data and dependency versions](../reproducibility/matched_water/README.md). From the repository root, run `python reproducibility/sodium_measurement/plan_checks.py` to regenerate the three TSV files.
