# How long do two ions stay paired?

**Phases 15159–16158.** In our primary simulation test, the UAD sphere recovered the known mean breakup time to within a factor of two in **135 of 200 cases (67.5%)**. Ordinary least squares succeeded in **137 (68.5%)**. Under strong conductivity interference, success fell to **26 of 200** for the sphere and **24** for ordinary math. The sphere can recover lifetimes when the signal and the chemical assumptions support the inference. This study found no accuracy advantage over ordinary math on the primary test.

We used two papers by Richard Buchner and colleagues in different ways. The 1992 aqueous study supplies ion-pair models, association constants, formation rates and evidence that rotation changes with concentration. The 1995 paper connects the measured relaxation rate to those quantities and gives numerical kinetic fits for several salts and solvents. The 1,000 numbered phases are simulations with known answers. Separate calculations below check what can be recovered from the papers' published experimental results. [1992 experimental paper](https://doi.org/10.1002/bbpc.19920961015) · [1995 kinetic model and results](https://doi.org/10.1016/0167-7322(95)92021-3) · [Protocol fixed before fitting](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/1f992c08b08a885004cd82eabe60114529282959)

## What the instrument measures

An ion pair has a dipole. Its electrical signal can lose its original orientation when the pair turns, even if the same two ions remain together. Chemical formation and breakup also affect how a solution responds. In the papers' single-step approximation, with free-ion concentration sum x, the observed rate is

$$
r(x)=1/\tau_{IP}=r_{rot}+k_{off}+k_{on}x,\qquad L=1/k_{off}.
$$

Here L is a **mean** duration for a pair with a constant breakup rate. Fitting a line yields a slope and an intercept. The slope estimates the formation rate. The intercept combines rotation and breakup. An independently appropriate equilibrium association constant K can separate them, since K = k_on/k_off and L = K/k_on under this model. An independent rotation measurement could instead constrain the intercept. Multistep chemistry, activity corrections and changing viscosity can alter this interpretation. [1992 Eqs. 5–6 and 17–19](https://doi.org/10.1002/bbpc.19920961015) · [1995 Eq. 30 and discussion](https://doi.org/10.1016/0167-7322(95)92021-3)

We constructed an exact example with mean lifetimes of **0.182 ns and 0.546 ns**. Changing how much of the same intercept came from rotation produced identical rates at all six concentrations, identical synthetic spectra and the same point on the UAD sphere. The two cases have different equilibrium constants. This is why a second physical measurement matters, even for a perfectly noiseless instrument. [200 matched counterexamples](../results/pair_lifetime/same_signal.tsv)

## Two checks against published experiments

**Aqueous salts.** We combined the solvent-shared association constant in 1992 Table 3 with the formation rate in Table 5. For comparison we inverted the published dissociation rate in the viscosity-dependent 1995 Table 1 fit. Both papers draw on related measurements. Agreement tests numerical and model consistency. It cannot establish accuracy against an independently tracked pair.

| Salt in water, 25 °C | Reconstructed from 1992 | From 1995 fitted breakup rate |
|---|---:|---:|
| Magnesium sulfate | 68.3 ns | 66.7 ns |
| Cadmium sulfate | 141.6 ns | 133.3 ns |
| Sodium sulfate | 2.73 ns | 2.70 ns |

The choice of K matters in practice. In an exploratory sensitivity check, using the alternative literature association constants tabulated in the 1992 paper puts the sodium sulfate result at **0.70–0.83 ns**, with the same formation rate. Those constants can count different associated species. The 1992 authors themselves discuss a possible two-solvent-separated structure for sodium sulfate. The table above uses the solvent-shared convention for a like-for-like calculation. [Inputs, source uncertainties and calculations](../results/pair_lifetime/aqueous_check.tsv)

**Two nonaqueous salts.** We digitized four visible experimental markers for each of the two series in 1995 Figure 3. Leaving one concentration out at a time tests the ability to predict a measurable relaxation rate. For conversion to a conditional lifetime, we used K implied by the same paper's kinetic fit. These conversions reuse source information. The eight measured rates supply no independent breakup-time labels.

| Salt and solvent | Sphere lifetime | Ordinary lifetime | Published fit implies | Mean held-out rate error, sphere / ordinary |
|---|---:|---:|---:|---:|
| Tetrabutylammonium bromide in acetonitrile | 2.84 ns | 2.83 ns | 2.86 ns | 6.1% / 6.0% |
| Sodium perchlorate in dimethylformamide | 0.663 ns | 0.653 ns | 0.667 ns | 10.4% / 10.0% |

Both methods reconstructed the published scale. Ordinary math had slightly smaller held-out rate error for both series. There were only four markers per salt. Digitization sensitivity is recorded separately from measurement and model uncertainty. [Digitized markers](../results/pair_lifetime/figure3_points.tsv) · [All held-out predictions](../results/pair_lifetime/figure3_holdout.tsv) · [Conditional lifetimes and digitization sensitivity](../results/pair_lifetime/figure3_fits.tsv)

## Performance when the breakup time is known

The controlled benchmark spans five chemical parameter sets, four concentration spans, five observation conditions and ten seeded draws per salt. The 50 underlying kinetic draws are reused across conditions. Each phase generates six synthetic spectra at 48 frequencies. Both estimators receive the same extracted relaxation rates and equilibrium anchor. Ordinary fitting compares the rates directly. The sphere fits their relative shape using square-root coordinates, retains the total rate, and decodes these two readings to a slope and a lifetime. A success means the estimate lies between half and twice the true lifetime. All boundary fits count as failures in the denominator.

| Condition | Sphere successes / 200 | Ordinary successes / 200 | Sphere unresolved | Ordinary unresolved |
|---|---:|---:|---:|---:|
| Clean spectra, correct K | 200 | 200 | 0 | 0 |
| Moderate conductivity interference, correct K | 135 | 137 | 26 | 25 |
| Strong conductivity interference, correct K | 26 | 24 | 119 | 119 |
| Rotation slows with concentration, model assumes constant rotation | 91 | 90 | 69 | 69 |
| Supplied K is 50% too high | 129 | 131 | 26 | 25 |

In the primary moderate condition, the paired sphere-minus-ordinary success difference was **−1.0 percentage point**. Its 95% bootstrap interval was **−2.5 to 0.0 points** across the specified simulated draws. The median multiplicative error among resolved cases was **1.32×** for the sphere and **1.26×** for ordinary fitting. Simply calling the lowest-concentration dielectric time the lifetime succeeded in **0 of 200** primary cases. [Primary comparison](../results/pair_lifetime/primary.tsv) · [Full condition breakdown](../results/pair_lifetime/summary.tsv)

Concentration span mattered. In the primary simulation, moving the upper free-ion sum from 0.08 to 1.00 mol/L raised sphere recovery from 15/50 to 49/50. A wider span helps estimate a slope in this model. The 1992 paper also documents concentration regions where viscosity or additional species can invalidate a simple slope interpretation. Extending the experimental range without separately checking those effects may introduce error. These simulations assume the solvent contribution is removed exactly, adopt illustrative noise and masking levels, and use a single relaxation process. Their success percentages describe this benchmark. The papers do not independently establish either method's accuracy on individual physical pair lifetimes.

![Recovery by observation condition and related aqueous fitted lifetimes](../results/pair_lifetime/recovery.png)

## What would settle the physical test?

Use a salt and solvent with a separately measured association constant or rotational time. Lock both estimators before scoring. Compare their lifetime estimates against a separately obtained kinetic measurement with a matched definition of the pair, temperature, concentration and treatment of rebinding. Such a comparison would test whether the sphere adds accuracy beyond ordinary fitting. The present study concerns solution chemistry. A link to ion pumps or subjective experience would require separate measurements.

[All 1,000 phases](../results/pair_lifetime/phases.tsv) · [7,000 perspective questions and answers](../results/pair_lifetime/questions.tsv.gz) · [Code, synthetic spectra and reproduction guide](../reproducibility/pair_lifetime/README.md)
