# Phases 13059–14058 · Does hydration help predict which ion leaves?

**Hydration added predictive information in three of four held-out comparisons.** We tracked individually identified sodium and potassium ions in published simulations of the bacterial NavMs channel. We asked whether an ion currently near the channel’s selectivity filter would leave that region within the next 0.5 or 2 nanoseconds. After accounting for current position and recent motion, the UAD water-contact angle improved the forecast for both ions at 2 ns and for potassium at 0.5 ns. At 0.5 ns for sodium, adding hydration made essentially no difference and slightly increased error. The frozen criterion required an improvement in all four comparisons.

The two trajectories here are independent of the previous rotary-pump study. This study provides explicit positions for water, protein and ions in the same frames, which makes the proposed test possible in a different system. The original simulations and data were deposited by Yury Trofimov, Anton Chugunov and Alexander Vassilevski. UAD contributes the selection rule, comparative forecasts and reproduction package. [Source paper](https://pubmed.ncbi.nlm.nih.gov/40494350/) · [Original archive](https://doi.org/10.5281/zenodo.14979942) · [Protocol fixed before scoring](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/64318deeb033d758e7875637fb7b1d4067127044)

## Seven questions

| Question | Answer |
| --- | --- |
| **Who?** | Every eligible sodium or potassium ion in the selected excerpt. Its topology atom index follows it across frames and repeat visits. |
| **What?** | Departure from a sphere of radius 1.00 nm. Confirmation requires two successive sampled frames outside within the forecast horizon. A later return is allowed. |
| **Where?** | The sphere is centered on the four Glu178 backbone Cα atoms of the selectivity filter. Their periodic images are reconciled before calculating the center. An ion can depart in either direction. |
| **Why?** | An ion nearer the edge may also have more water around it. Adding hydration to a model that already knows its position asks what the water measurements contribute. |
| **When?** | Samples are 50 ps apart. The first 1,024 frames span 51.15 ns per excerpt, beginning at 300 ns for sodium and 2,700 ns for potassium in the source timelines. Training uses early checkpoints. The 250 late checkpoints per species are fully separated from the training label windows. |
| **How?** | Compare ordinary coordinates, water fraction, the UAD hydration angle, physical triangle widths and pairs of those readings in fixed logistic models. Fit all scaling on the training data. |
| **If?** | If adding hydration reduces error in both species at both horizons, it meets the specified consistency test. It passed three cells. Giving each nonempty checkpoint equal weight preserved those three directions. |

One phase is one species, checkpoint and forecast horizon. The 1,000 phases comprise 250 sodium checkpoints at each horizon (13059–13558), and 250 potassium checkpoints at each horizon (13559–14058). One potassium checkpoint had no ion in the region and appears as empty at both horizons. The 998 nonempty phases have a prediction for each eligible ion. [All phases](../results/channel_exit/phases.tsv) · [Seven questions and answers per phase](../results/channel_exit/questions.tsv) · [Individual predictions](../results/channel_exit/predictions.tsv)

## What the extra readings buy

The ordinary position model knows each ion’s distance from the center, its signed displacement along the simulation box z-axis, and the change in both over the preceding 0.2 ns. The hydration reading counts water oxygens W and protein oxygens P within 0.32 nm. The ordinary fraction is q = (W+0.5)/(W+P+1). The UAD angle is a = arcsin(√q), in radians. The two are reversible descriptions of the same counts after normalization. Distinct probability predictions can result because logistic regression is linear in its selected inputs before converting its score into a probability.

The second DNE reading b is the mean of the six triangle semiperimeters formed by the ion and pairs of Glu178 Cα landmarks, measured in units of 1 nm. For two landmarks at distances d₁ and d₂ from the ion and separation g, the width is (d₁+d₂+g)/2. DNE stores [a ∣ b] on the project's sphere and decodes both before fitting. This retains the separate information about contact proportions and physical size. The ordinary method with q and b is also included in the scores. [Preceding dual-width calculation](PHASE_10057_DUAL_TENSOR_WIDTH.md) · [Three-site geometry](https://github.com/openai/math/tree/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026)

| Test species and horizon | Training-frequency baseline | Water fraction alone | DNE hydration + width | Position and motion | Position and motion + hydration angle |
| --- | ---: | ---: | ---: | ---: | ---: |
| Sodium, 0.5 ns | 0.07390 | 0.07202 | 0.06643 | 0.06775 | 0.06776 |
| Sodium, 2 ns | 0.15589 | 0.14595 | 0.17392 | 0.13847 | 0.13798 |
| Potassium, 0.5 ns | 0.08811 | 0.08520 | 0.07877 | 0.08187 | 0.08089 |
| Potassium, 2 ns | 0.21684 | 0.20855 | 0.20944 | 0.21805 | 0.21212 |

Scores are held-out mean squared probability errors (Brier scores); smaller is better. Each model in this table trains on earlier data from the same species and trajectory. DNE's two readings alone beat position at the shorter horizon in both trajectories, but were worse than the baseline for sodium at 2 ns. The ordinary water fraction alone beat the training frequency in all four cells. Neither the use of two readings nor a spherical representation guaranteed the lowest error.

**Cutoff sensitivity.** At 0.25 nm instead of 0.32 nm, adding the hydration angle helped sodium at both horizons and potassium at 2 ns, while worsening potassium at 0.5 ns. Across all in-region frames, median water counts fell from 6 to 4 for sodium and from 5 to 0 for potassium. The cutoff affects what each species' model can observe.

**Cross-species transfer.** Training on potassium and testing on sodium at 2 ns worsened the position model when hydration was added (0.18020 to 0.19559). Training on sodium and testing on potassium at 2 ns produced a small improvement (0.23389 to 0.23334). At 0.5 ns the same addition increased error in both cross-species directions. These transfers change the simulated trajectory as well as the ion species. [All models, transfer directions and equal-checkpoint scores](../results/channel_exit/scores.tsv)

## How many distinct departures did we actually see?

| Coverage | Sodium | Potassium |
| --- | ---: | ---: |
| Distinct ions ever inside, entire excerpt | 6 | 7 |
| Contiguous visits, entire excerpt | 34 | 39 |
| Departures confirmed by two outside frames, entire excerpt | 27 | 30 |
| Distinct ions at held-out checkpoints | 3 | 3 |
| Distinct confirmed departures captured by held-out forecasts | 9 | 9 |
| Positive ion forecasts, 0.5 ns / 2 ns | 32 / 77 | 37 / 120 |
| Eligible ion forecasts per horizon | 400 | 379 |

Across the held-out forecasts, one sodium ion accounted for eight of nine distinct departures and one potassium ion accounted for seven of nine. Several positive windows can refer to the same crossing. One sodium and two potassium identities appeared in both the early training and late test sets. The primary split tests new time windows; it cannot establish transfer to a new simulation of the same species.

![Timeline of every observed visit and confirmed boundary departure, with late test interval shaded](../results/channel_exit/visits.png)

A check added after scoring removed each of the three held-out ions in turn, keeping the original model fixed. At 2 ns, adding hydration to position retained its direction of improvement under all three exclusions in both species. At 0.5 ns its direction changed with the omitted ion in both species. These are sensitivity checks on the same two trajectories. The next discriminating evidence would be an independently initialized simulation per species, or the missing full contact trajectories for both releasing and non-releasing ions in the original pump. [Visit inventory](../results/channel_exit/inventory.tsv) · [Identity sensitivity](../results/channel_exit/identity_sensitivity.tsv) · [Every visit](../results/channel_exit/inputs/visits.tsv)

## Evidence boundary and verification

This endpoint is departure from a defined neighborhood in a **channel**. We did not use which side of the membrane an ion ultimately reached to label the outcome. These results therefore leave whole-channel permeation, complete rotary-pump exit and subjective experience unresolved. They do provide a system with a physical measurement of the ion’s local environment and a future outcome tied to that same ion.

The checks reconstruct future outcomes from contiguous visits, recalculate Brier scores and inspect 16 original trajectory frames with an independent full-box oxygen count. The release includes reduced input measurements, original-file digests, code, 1,000 numbered cases and their 7,000 questions and answers. [Reproduction instructions](../reproducibility/channel_exit/README.md) · [Compressed measurements](../results/channel_exit/inputs/readings.tsv.gz) · [Source hashes](../results/channel_exit/inputs/source_hashes.tsv)
