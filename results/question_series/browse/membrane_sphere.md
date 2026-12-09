# Membrane network and sham pulses · Spherical versus ordinary pooling

Every heading opens one four-test series. Score means ordinary loss minus spherical loss.

## Phase 21975

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: both [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -2.29150604177941e-06 | 94 | Ordinary 0.2408781419, sphere 0.2408804334. Source rule groups 109/305, 37/94. Destination 103/271, 45/98. |
| Forward log loss | fail | -4.86690566314785e-06 | 94 | Ordinary 0.6748549873, sphere 0.6748598542. Source rule groups 109/305, 37/94. Destination 103/271, 45/98. |
| Reverse Brier loss | pass | 3.36584998805733e-06 | 94 | Ordinary 0.2329653977, sphere 0.2329620318. Source rule groups 103/271, 45/98. Destination 109/305, 37/94. |
| Reverse log loss | pass | 6.94174217041876e-06 | 94 | Ordinary 0.6587250535, sphere 0.6587181117. Source rule groups 103/271, 45/98. Destination 109/305, 37/94. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21980

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: both [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -3.41085213279024e-06 | 94 | Ordinary 0.2178422092, sphere 0.2178456201. Source rule groups 84/305, 23/94. Destination 83/271, 33/98. |
| Forward log loss | fail | -8.87329958931815e-06 | 94 | Ordinary 0.6282519306, sphere 0.6282608039. Source rule groups 84/305, 23/94. Destination 83/271, 33/98. |
| Reverse Brier loss | pass | 2.47673879319454e-06 | 94 | Ordinary 0.1986310925, sphere 0.1986286158. Source rule groups 83/271, 33/98. Destination 84/305, 23/94. |
| Reverse log loss | pass | 5.6531277409233e-06 | 94 | Ordinary 0.5870763278, sphere 0.5870706747. Source rule groups 83/271, 33/98. Destination 84/305, 23/94. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21985

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: both [coupling of at least one model unit] and [an 18 ms pulse interval]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.000167105413439034 | 62 | Ordinary 0.2418758122, sphere 0.2420429176. Source rule groups 135/337, 11/62. Destination 124/303, 24/66. |
| Forward log loss | fail | -0.000420798013403445 | 62 | Ordinary 0.6773197628, sphere 0.6777405608. Source rule groups 135/337, 11/62. Destination 124/303, 24/66. |
| Reverse Brier loss | pass | 5.05304747605573e-06 | 62 | Ordinary 0.2321042306, sphere 0.2320991776. Source rule groups 124/303, 24/66. Destination 135/337, 11/62. |
| Reverse log loss | pass | 1.06854365606868e-05 | 62 | Ordinary 0.6569272993, sphere 0.6569166138. Source rule groups 124/303, 24/66. Destination 135/337, 11/62. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21990

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: both [coupling of at least one model unit] and [an 18 ms pulse interval]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.000237435461967167 | 62 | Ordinary 0.2185786068, sphere 0.2188160422. Source rule groups 100/337, 7/62. Destination 96/303, 20/66. |
| Forward log loss | fail | -0.000763701532356165 | 62 | Ordinary 0.6308063368, sphere 0.6315700383. Source rule groups 100/337, 7/62. Destination 96/303, 20/66. |
| Reverse Brier loss | pass | 5.60680349981357e-07 | 62 | Ordinary 0.1982000898, sphere 0.1981995291. Source rule groups 96/303, 20/66. Destination 100/337, 7/62. |
| Reverse log loss | pass | 1.30912053319943e-06 | 62 | Ordinary 0.5860863188, sphere 0.5860850097. Source rule groups 96/303, 20/66. Destination 100/337, 7/62. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21995

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: both [coupling of at least one model unit] and [a ring topology]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 4.18472298008288e-07 | 47 | Ordinary 0.2416907123, sphere 0.2416902938. Source rule groups 128/352, 18/47. Destination 133/320, 15/49. |
| Forward log loss | pass | 8.91158128513148e-07 | 47 | Ordinary 0.6765923591, sphere 0.676591468. Source rule groups 128/352, 18/47. Destination 133/320, 15/49. |
| Reverse Brier loss | fail | -3.51704677828413e-06 | 47 | Ordinary 0.2338552229, sphere 0.23385874. Source rule groups 133/320, 15/49. Destination 128/352, 18/47. |
| Reverse log loss | fail | -7.76669363822258e-06 | 47 | Ordinary 0.6605934578, sphere 0.6606012245. Source rule groups 133/320, 15/49. Destination 128/352, 18/47. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22000

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: both [coupling of at least one model unit] and [a ring topology]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 5.64703177108328e-07 | 47 | Ordinary 0.2178535436, sphere 0.2178529789. Source rule groups 93/352, 14/47. Destination 103/320, 13/49. |
| Forward log loss | pass | 1.36234265879498e-06 | 47 | Ordinary 0.6282625976, sphere 0.6282612353. Source rule groups 93/352, 14/47. Destination 103/320, 13/49. |
| Reverse Brier loss | pass | 2.42239929726384e-07 | 47 | Ordinary 0.1987556176, sphere 0.1987553753. Source rule groups 103/320, 13/49. Destination 93/352, 14/47. |
| Reverse log loss | pass | 5.20024502237426e-07 | 47 | Ordinary 0.5873733492, sphere 0.5873728291. Source rule groups 103/320, 13/49. Destination 93/352, 14/47. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22005

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: both [coupling of at least one model unit] and [receiver-localized potassium]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -5.13467453888694e-07 | 41 | Ordinary 0.2410371937, sphere 0.2410377072. Source rule groups 129/344, 17/55. Destination 134/328, 14/41. |
| Forward log loss | fail | -1.11159501325897e-06 | 41 | Ordinary 0.6751867235, sphere 0.6751878351. Source rule groups 129/344, 17/55. Destination 134/328, 14/41. |
| Reverse Brier loss | pass | 3.91950063372004e-06 | 41 | Ordinary 0.2328533498, sphere 0.2328494303. Source rule groups 134/328, 14/41. Destination 129/344, 17/55. |
| Reverse log loss | pass | 8.36899021394721e-06 | 41 | Ordinary 0.6584897694, sphere 0.6584814004. Source rule groups 134/328, 14/41. Destination 129/344, 17/55. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22010

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: both [coupling of at least one model unit] and [receiver-localized potassium]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 5.12134031149802e-06 | 41 | Ordinary 0.2166496394, sphere 0.2166445181. Source rule groups 96/344, 11/55. Destination 108/328, 8/41. |
| Forward log loss | pass | 1.45990621568393e-05 | 41 | Ordinary 0.6251719635, sphere 0.6251573644. Source rule groups 96/344, 11/55. Destination 108/328, 8/41. |
| Reverse Brier loss | pass | 3.38748379882237e-05 | 41 | Ordinary 0.197598943, sphere 0.1975650682. Source rule groups 108/328, 8/41. Destination 96/344, 11/55. |
| Reverse log loss | pass | 8.80127810515274e-05 | 41 | Ordinary 0.5845301235, sphere 0.5844421107. Source rule groups 108/328, 8/41. Destination 96/344, 11/55. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22015

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: both [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -3.11176640951927e-06 | 64 | Ordinary 0.2411281466, sphere 0.2411312584. Source rule groups 119/335, 27/64. Destination 120/305, 28/64. |
| Forward log loss | fail | -6.54699351598786e-06 | 64 | Ordinary 0.6754007679, sphere 0.6754073149. Source rule groups 119/335, 27/64. Destination 120/305, 28/64. |
| Reverse Brier loss | pass | 1.80992197035268e-07 | 64 | Ordinary 0.2329291538, sphere 0.2329289728. Source rule groups 120/305, 28/64. Destination 119/335, 27/64. |
| Reverse log loss | pass | 3.79108634929182e-07 | 64 | Ordinary 0.6586630616, sphere 0.6586626825. Source rule groups 120/305, 28/64. Destination 119/335, 27/64. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22020

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: both [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.16319396739617e-06 | 64 | Ordinary 0.217349531, sphere 0.2173506942. Source rule groups 92/335, 15/64. Destination 99/305, 17/64. |
| Forward log loss | fail | -3.01036687833101e-06 | 64 | Ordinary 0.6269868253, sphere 0.6269898356. Source rule groups 92/335, 15/64. Destination 99/305, 17/64. |
| Reverse Brier loss | pass | 5.68039409329368e-06 | 64 | Ordinary 0.1982999462, sphere 0.1982942658. Source rule groups 99/305, 17/64. Destination 92/335, 15/64. |
| Reverse log loss | pass | 1.36393052589945e-05 | 64 | Ordinary 0.5862933527, sphere 0.5862797134. Source rule groups 99/305, 17/64. Destination 92/335, 15/64. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22025

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: both [mean added potassium of at least 0.4 mM] and [a ring topology]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 2.05662695612618e-06 | 38 | Ordinary 0.2429900945, sphere 0.2429880379. Source rule groups 114/341, 32/58. Destination 133/331, 15/38. |
| Forward log loss | pass | 2.77757498046149e-06 | 38 | Ordinary 0.6793714173, sphere 0.6793686397. Source rule groups 114/341, 32/58. Destination 133/331, 15/38. |
| Reverse Brier loss | fail | -3.22190340795725e-08 | 38 | Ordinary 0.2334065493, sphere 0.2334065815. Source rule groups 133/331, 15/38. Destination 114/341, 32/58. |
| Reverse log loss | fail | -6.71706537058725e-08 | 38 | Ordinary 0.6596568383, sphere 0.6596569054. Source rule groups 133/331, 15/38. Destination 114/341, 32/58. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22030

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: both [mean added potassium of at least 0.4 mM] and [a ring topology]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 1.67238861402408e-05 | 38 | Ordinary 0.219301577, sphere 0.2192848531. Source rule groups 86/341, 21/58. Destination 108/331, 8/38. |
| Forward log loss | pass | 3.74009209137549e-05 | 38 | Ordinary 0.6318602195, sphere 0.6318228186. Source rule groups 86/341, 21/58. Destination 108/331, 8/38. |
| Reverse Brier loss | fail | -3.80938913575046e-05 | 38 | Ordinary 0.2001118333, sphere 0.2001499272. Source rule groups 108/331, 8/38. Destination 86/341, 21/58. |
| Reverse log loss | fail | -9.80873922727943e-05 | 38 | Ordinary 0.5906380136, sphere 0.590736101. Source rule groups 108/331, 8/38. Destination 86/341, 21/58. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22035

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: both [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -5.58935495681423e-06 | 39 | Ordinary 0.2406601538, sphere 0.2406657432. Source rule groups 122/342, 24/57. Destination 127/330, 21/39. |
| Forward log loss | fail | -1.17207650920381e-05 | 39 | Ordinary 0.6744042264, sphere 0.6744159472. Source rule groups 122/342, 24/57. Destination 127/330, 21/39. |
| Reverse Brier loss | pass | 4.88949464250155e-06 | 39 | Ordinary 0.2329937163, sphere 0.2329888268. Source rule groups 127/330, 21/39. Destination 122/342, 24/57. |
| Reverse log loss | pass | 9.89641231963212e-06 | 39 | Ordinary 0.6587734909, sphere 0.6587635944. Source rule groups 127/330, 21/39. Destination 122/342, 24/57. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22040

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: both [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.00012655563588157 | 39 | Ordinary 0.2136656671, sphere 0.2135391115. Source rule groups 102/342, 5/57. Destination 112/330, 4/39. |
| Forward log loss | pass | 0.000445085840885873 | 39 | Ordinary 0.6169985179, sphere 0.6165534321. Source rule groups 102/342, 5/57. Destination 112/330, 4/39. |
| Reverse Brier loss | pass | 0.000331021035187229 | 39 | Ordinary 0.1938217746, sphere 0.1934907535. Source rule groups 112/330, 4/39. Destination 102/342, 5/57. |
| Reverse log loss | pass | 0.000998954491542969 | 39 | Ordinary 0.5746642922, sphere 0.5736653377. Source rule groups 112/330, 4/39. Destination 102/342, 5/57. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22045

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: both [an 18 ms pulse interval] and [a ring topology]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 7.20654666080955e-07 | 27 | Ordinary 0.2417133905, sphere 0.2417126698. Source rule groups 131/362, 15/37. Destination 139/342, 9/27. |
| Forward log loss | pass | 1.51415508098385e-06 | 27 | Ordinary 0.6766399766, sphere 0.6766384624. Source rule groups 131/362, 15/37. Destination 139/342, 9/27. |
| Reverse Brier loss | fail | -1.64599887916839e-06 | 27 | Ordinary 0.2335877919, sphere 0.2335894379. Source rule groups 139/342, 9/27. Destination 131/362, 15/37. |
| Reverse log loss | fail | -3.53738171410267e-06 | 27 | Ordinary 0.660037725, sphere 0.6600412624. Source rule groups 139/342, 9/27. Destination 131/362, 15/37. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22050

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: both [an 18 ms pulse interval] and [a ring topology]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 4.38530097163214e-06 | 27 | Ordinary 0.2181758444, sphere 0.2181714591. Source rule groups 95/362, 12/37. Destination 110/342, 6/27. |
| Forward log loss | pass | 1.03820389714127e-05 | 27 | Ordinary 0.6290629119, sphere 0.6290525298. Source rule groups 95/362, 12/37. Destination 110/342, 6/27. |
| Reverse Brier loss | fail | -8.79480570153968e-06 | 27 | Ordinary 0.1990256037, sphere 0.1990343985. Source rule groups 110/342, 6/27. Destination 95/362, 12/37. |
| Reverse log loss | fail | -2.227788761755e-05 | 27 | Ordinary 0.588026433, sphere 0.5880487108. Source rule groups 110/342, 6/27. Destination 95/362, 12/37. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22055

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: both [an 18 ms pulse interval] and [receiver-localized potassium]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -4.49172674915621e-07 | 30 | Ordinary 0.2413246771, sphere 0.2413251263. Source rule groups 135/365, 11/34. Destination 137/339, 11/30. |
| Forward log loss | fail | -9.86542726844064e-07 | 30 | Ordinary 0.6758070059, sphere 0.6758079925. Source rule groups 135/365, 11/34. Destination 137/339, 11/30. |
| Reverse Brier loss | pass | 6.20291833480779e-07 | 30 | Ordinary 0.2331853825, sphere 0.2331847622. Source rule groups 137/339, 11/30. Destination 135/365, 11/34. |
| Reverse log loss | pass | 1.30755989502518e-06 | 30 | Ordinary 0.6591939287, sphere 0.6591926211. Source rule groups 137/339, 11/30. Destination 135/365, 11/34. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22060

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: both [an 18 ms pulse interval] and [receiver-localized potassium]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -5.44689084522321e-06 | 30 | Ordinary 0.216561918, sphere 0.2165673649. Source rule groups 103/365, 4/34. Destination 110/339, 6/30. |
| Forward log loss | fail | -1.56357130280949e-05 | 30 | Ordinary 0.6249296843, sphere 0.62494532. Source rule groups 103/365, 4/34. Destination 110/339, 6/30. |
| Reverse Brier loss | pass | 4.30015999428046e-05 | 30 | Ordinary 0.1972298166, sphere 0.197186815. Source rule groups 110/339, 6/30. Destination 103/365, 4/34. |
| Reverse log loss | pass | 0.000111146216884128 | 30 | Ordinary 0.5836588797, sphere 0.5835477335. Source rule groups 110/339, 6/30. Destination 103/365, 4/34. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22065

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: both [a ring topology] and [receiver-localized potassium]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -3.67956400987302e-07 | 24 | Ordinary 0.2414580721, sphere 0.2414584401. Source rule groups 135/375, 11/24. Destination 138/345, 10/24. |
| Forward log loss | fail | -7.7626185890356e-07 | 24 | Ordinary 0.6760997764, sphere 0.6761005526. Source rule groups 135/375, 11/24. Destination 138/345, 10/24. |
| Reverse Brier loss | fail | -8.75574196201878e-08 | 24 | Ordinary 0.2331771959, sphere 0.2331772835. Source rule groups 138/345, 10/24. Destination 135/375, 11/24. |
| Reverse log loss | fail | -1.80817628647745e-07 | 24 | Ordinary 0.65917984, sphere 0.6591800208. Source rule groups 138/345, 10/24. Destination 135/375, 11/24. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22070

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: both [a ring topology] and [receiver-localized potassium]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 2.25503762885104e-09 | 24 | Ordinary 0.2175543757, sphere 0.2175543734. Source rule groups 101/375, 6/24. Destination 110/345, 6/24. |
| Forward log loss | pass | 6.38667863039899e-09 | 24 | Ordinary 0.627503404, sphere 0.6275033976. Source rule groups 101/375, 6/24. Destination 110/345, 6/24. |
| Reverse Brier loss | pass | 1.94753205556841e-06 | 24 | Ordinary 0.1984639154, sphere 0.1984619679. Source rule groups 110/345, 6/24. Destination 101/375, 6/24. |
| Reverse log loss | pass | 4.73071341688946e-06 | 24 | Ordinary 0.5866904211, sphere 0.5866856904. Source rule groups 110/345, 6/24. Destination 101/375, 6/24. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22075

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: at least one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.54764431159471e-07 | 85 | Ordinary 0.2413793832, sphere 0.2413795379. Source rule groups 40/107, 106/292. Destination 36/85, 112/284. |
| Forward log loss | fail | -3.32097728761305e-07 | 85 | Ordinary 0.6759242222, sphere 0.6759245543. Source rule groups 40/107, 106/292. Destination 36/85, 112/284. |
| Reverse Brier loss | pass | 6.20036768317345e-07 | 85 | Ordinary 0.2333052377, sphere 0.2333046177. Source rule groups 36/85, 112/284. Destination 40/107, 106/292. |
| Reverse log loss | pass | 1.2817870944648e-06 | 85 | Ordinary 0.6594433285, sphere 0.6594420467. Source rule groups 36/85, 112/284. Destination 40/107, 106/292. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22080

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: at least one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -6.71242279421669e-05 | 85 | Ordinary 0.2151469493, sphere 0.2152140735. Source rule groups 40/107, 67/292. Destination 36/85, 80/284. |
| Forward log loss | fail | -0.000158536053350478 | 85 | Ordinary 0.6218263126, sphere 0.6219848487. Source rule groups 40/107, 67/292. Destination 36/85, 80/284. |
| Reverse Brier loss | pass | 1.0687667342385e-05 | 85 | Ordinary 0.1956740455, sphere 0.1956633578. Source rule groups 36/85, 80/284. Destination 40/107, 67/292. |
| Reverse log loss | pass | 2.60200323208837e-05 | 85 | Ordinary 0.5802377186, sphere 0.5802116985. Source rule groups 36/85, 80/284. Destination 40/107, 67/292. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22085

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: at least one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.11185364008726e-05 | 113 | Ordinary 0.2403617307, sphere 0.2403728492. Source rule groups 61/143, 85/256. Destination 52/113, 96/256. |
| Forward log loss | fail | -2.35959050889356e-05 | 113 | Ordinary 0.6737886646, sphere 0.6738122605. Source rule groups 61/143, 85/256. Destination 52/113, 96/256. |
| Reverse Brier loss | pass | 3.22409196740203e-06 | 113 | Ordinary 0.2320126768, sphere 0.2320094527. Source rule groups 52/113, 96/256. Destination 61/143, 85/256. |
| Reverse log loss | pass | 6.761143440559e-06 | 113 | Ordinary 0.6567471179, sphere 0.6567403568. Source rule groups 52/113, 96/256. Destination 61/143, 85/256. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22090

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: at least one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.16275426063905e-05 | 113 | Ordinary 0.2173645335, sphere 0.217376161. Source rule groups 44/143, 63/256. Destination 39/113, 77/256. |
| Forward log loss | fail | -2.90943621547024e-05 | 113 | Ordinary 0.6270844107, sphere 0.6271135051. Source rule groups 44/143, 63/256. Destination 39/113, 77/256. |
| Reverse Brier loss | pass | 3.16160403285304e-06 | 113 | Ordinary 0.1980475277, sphere 0.1980443661. Source rule groups 39/113, 77/256. Destination 44/143, 63/256. |
| Reverse log loss | pass | 7.27906514452759e-06 | 113 | Ordinary 0.5857218615, sphere 0.5857145824. Source rule groups 39/113, 77/256. Destination 44/143, 63/256. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22095

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: at least one of [coupling of at least one model unit] and [a ring topology]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -2.58107696718413e-06 | 130 | Ordinary 0.2410174626, sphere 0.2410200437. Source rule groups 62/158, 84/241. Destination 57/130, 91/239. |
| Forward log loss | fail | -5.51557415784387e-06 | 130 | Ordinary 0.6751558767, sphere 0.6751613923. Source rule groups 62/158, 84/241. Destination 57/130, 91/239. |
| Reverse Brier loss | pass | 2.46177102866674e-06 | 130 | Ordinary 0.2329697512, sphere 0.2329672894. Source rule groups 57/130, 91/239. Destination 62/158, 84/241. |
| Reverse log loss | pass | 5.10829052491335e-06 | 130 | Ordinary 0.6587379995, sphere 0.6587328912. Source rule groups 57/130, 91/239. Destination 62/158, 84/241. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22100

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: at least one of [coupling of at least one model unit] and [a ring topology]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -9.48870639394528e-07 | 130 | Ordinary 0.2175922337, sphere 0.2175931826. Source rule groups 44/158, 63/241. Destination 42/130, 74/239. |
| Forward log loss | fail | -2.40127569584025e-06 | 130 | Ordinary 0.6276046917, sphere 0.627607093. Source rule groups 44/158, 63/241. Destination 42/130, 74/239. |
| Reverse Brier loss | pass | 4.42494581476272e-07 | 130 | Ordinary 0.1984416164, sphere 0.1984411739. Source rule groups 42/130, 74/239. Destination 44/158, 63/241. |
| Reverse log loss | pass | 1.02104164778627e-06 | 130 | Ordinary 0.5866466643, sphere 0.5866456433. Source rule groups 42/130, 74/239. Destination 44/158, 63/241. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22105

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: at least one of [coupling of at least one model unit] and [receiver-localized potassium]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.39478598142617e-05 | 132 | Ordinary 0.2413603514, sphere 0.2413742993. Source rule groups 68/156, 78/243. Destination 56/132, 92/237. |
| Forward log loss | fail | -3.03453343885041e-05 | 132 | Ordinary 0.6759478806, sphere 0.675978226. Source rule groups 68/156, 78/243. Destination 56/132, 92/237. |
| Reverse Brier loss | pass | 3.57650741661386e-07 | 132 | Ordinary 0.2324169899, sphere 0.2324166323. Source rule groups 56/132, 92/237. Destination 68/156, 78/243. |
| Reverse log loss | pass | 7.61486473210837e-07 | 132 | Ordinary 0.6575965051, sphere 0.6575957437. Source rule groups 56/132, 92/237. Destination 68/156, 78/243. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22110

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: at least one of [coupling of at least one model unit] and [receiver-localized potassium]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -6.67104039316357e-05 | 132 | Ordinary 0.2168798518, sphere 0.2169465622. Source rule groups 56/156, 51/243. Destination 47/132, 69/237. |
| Forward log loss | fail | -0.000171564242357758 | 132 | Ordinary 0.6261576921, sphere 0.6263292563. Source rule groups 56/156, 51/243. Destination 47/132, 69/237. |
| Reverse Brier loss | pass | 3.95186870030817e-06 | 132 | Ordinary 0.1964995837, sphere 0.1964956318. Source rule groups 47/132, 69/237. Destination 56/156, 51/243. |
| Reverse log loss | pass | 9.71777775848892e-06 | 132 | Ordinary 0.5821353637, sphere 0.5821256459. Source rule groups 47/132, 69/237. Destination 56/156, 51/243. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22115

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: at least one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -7.49198780042315e-07 | 125 | Ordinary 0.2406907973, sphere 0.2406915465. Source rule groups 44/131, 102/268. Destination 43/125, 105/244. |
| Forward log loss | fail | -1.58037100472797e-06 | 125 | Ordinary 0.6744430668, sphere 0.6744446472. Source rule groups 44/131, 102/268. Destination 43/125, 105/244. |
| Reverse Brier loss | pass | 6.99657226077566e-06 | 125 | Ordinary 0.2328808009, sphere 0.2328738043. Source rule groups 43/125, 105/244. Destination 44/131, 102/268. |
| Reverse log loss | pass | 1.48154961502334e-05 | 125 | Ordinary 0.658532677, sphere 0.6585178615. Source rule groups 43/125, 105/244. Destination 44/131, 102/268. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22120

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: at least one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -2.62317534230061e-05 | 125 | Ordinary 0.2171069995, sphere 0.2171332312. Source rule groups 44/131, 63/268. Destination 43/125, 73/244. |
| Forward log loss | fail | -6.52046364002512e-05 | 125 | Ordinary 0.6265244321, sphere 0.6265896367. Source rule groups 44/131, 63/268. Destination 43/125, 73/244. |
| Reverse Brier loss | pass | 2.08635650669753e-06 | 125 | Ordinary 0.1975420409, sphere 0.1975399545. Source rule groups 43/125, 73/244. Destination 44/131, 63/268. |
| Reverse log loss | pass | 4.92930009154957e-06 | 125 | Ordinary 0.5845555499, sphere 0.5845506206. Source rule groups 43/125, 73/244. Destination 44/131, 63/268. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22125

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: at least one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.52808881629385e-05 | 133 | Ordinary 0.2388313006, sphere 0.2388465815. Source rule groups 43/155, 103/244. Destination 44/133, 104/236. |
| Forward log loss | fail | -3.29503032368006e-05 | 133 | Ordinary 0.6704871335, sphere 0.6705200838. Source rule groups 43/155, 103/244. Destination 44/133, 104/236. |
| Reverse Brier loss | pass | 2.38534853193584e-05 | 133 | Ordinary 0.2301448011, sphere 0.2301209477. Source rule groups 44/133, 104/236. Destination 43/155, 103/244. |
| Reverse log loss | pass | 5.1374319360642e-05 | 133 | Ordinary 0.6527805637, sphere 0.6527291894. Source rule groups 44/133, 104/236. Destination 43/155, 103/244. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22130

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: at least one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -8.21337624495877e-07 | 133 | Ordinary 0.2175350692, sphere 0.2175358905. Source rule groups 43/155, 64/244. Destination 44/133, 72/236. |
| Forward log loss | fail | -2.07582853528621e-06 | 133 | Ordinary 0.6274585931, sphere 0.6274606689. Source rule groups 43/155, 64/244. Destination 44/133, 72/236. |
| Reverse Brier loss | pass | 1.59306217850652e-06 | 133 | Ordinary 0.1984390881, sphere 0.198437495. Source rule groups 44/133, 72/236. Destination 43/155, 64/244. |
| Reverse log loss | pass | 3.66659909456502e-06 | 133 | Ordinary 0.5866355542, sphere 0.5866318876. Source rule groups 44/133, 72/236. Destination 43/155, 64/244. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22135

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: at least one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.33801506641829e-05 | 144 | Ordinary 0.2399032647, sphere 0.2399166448. Source rule groups 42/144, 104/255. Destination 50/144, 98/225. |
| Forward log loss | fail | -2.93205539430019e-05 | 144 | Ordinary 0.6727865752, sphere 0.6728158958. Source rule groups 42/144, 104/255. Destination 50/144, 98/225. |
| Reverse Brier loss | pass | 1.19876462843227e-05 | 144 | Ordinary 0.2314770165, sphere 0.2314650289. Source rule groups 50/144, 98/225. Destination 42/144, 104/255. |
| Reverse log loss | pass | 2.55270557811826e-05 | 144 | Ordinary 0.6555957021, sphere 0.6555701751. Source rule groups 50/144, 98/225. Destination 42/144, 104/255. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22140

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: at least one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -5.13174569646835e-06 | 144 | Ordinary 0.2171501547, sphere 0.2171552864. Source rule groups 42/144, 65/255. Destination 50/144, 66/225. |
| Forward log loss | fail | -1.28080002169684e-05 | 144 | Ordinary 0.626502984, sphere 0.626515792. Source rule groups 42/144, 65/255. Destination 50/144, 66/225. |
| Reverse Brier loss | pass | 6.16530378272362e-06 | 144 | Ordinary 0.1980936874, sphere 0.198087522. Source rule groups 50/144, 66/225. Destination 42/144, 65/255. |
| Reverse log loss | pass | 1.42355953312023e-05 | 144 | Ordinary 0.5858144144, sphere 0.5858001788. Source rule groups 50/144, 66/225. Destination 42/144, 65/255. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22145

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: at least one of [an 18 ms pulse interval] and [a ring topology]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -9.86888000487074e-08 | 182 | Ordinary 0.241468172, sphere 0.2414682707. Source rule groups 73/202, 73/197. Destination 75/182, 73/187. |
| Forward log loss | fail | -2.12675983712884e-07 | 182 | Ordinary 0.6761152196, sphere 0.6761154323. Source rule groups 73/202, 73/197. Destination 75/182, 73/187. |
| Reverse Brier loss | pass | 4.27957128984469e-07 | 182 | Ordinary 0.2333750938, sphere 0.2333746659. Source rule groups 75/182, 73/187. Destination 73/202, 73/197. |
| Reverse log loss | pass | 8.89346129850921e-07 | 182 | Ordinary 0.6595894495, sphere 0.6595885601. Source rule groups 75/182, 73/187. Destination 73/202, 73/197. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22150

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: at least one of [an 18 ms pulse interval] and [a ring topology]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.32843535893823e-08 | 182 | Ordinary 0.2175961453, sphere 0.2175961586. Source rule groups 54/202, 53/197. Destination 58/182, 58/187. |
| Forward log loss | fail | -3.3743730254443e-08 | 182 | Ordinary 0.6276097637, sphere 0.6276097975. Source rule groups 54/202, 53/197. Destination 58/182, 58/187. |
| Reverse Brier loss | pass | 1.87667469481179e-07 | 182 | Ordinary 0.1984721244, sphere 0.1984719368. Source rule groups 58/182, 58/187. Destination 54/202, 53/197. |
| Reverse log loss | pass | 4.34281561489946e-07 | 182 | Ordinary 0.5867185333, sphere 0.586718099. Source rule groups 58/182, 58/187. Destination 54/202, 53/197. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22155

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: at least one of [an 18 ms pulse interval] and [receiver-localized potassium]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -5.5378850412624e-06 | 174 | Ordinary 0.2418084701, sphere 0.2418140079. Source rule groups 76/189, 70/210. Destination 77/195, 71/174. |
| Forward log loss | fail | -1.20932741221047e-05 | 174 | Ordinary 0.6768713614, sphere 0.6768834547. Source rule groups 76/189, 70/210. Destination 77/195, 71/174. |
| Reverse Brier loss | pass | 1.87149610003656e-07 | 174 | Ordinary 0.2335485727, sphere 0.2335483855. Source rule groups 77/195, 71/174. Destination 76/189, 70/210. |
| Reverse log loss | pass | 3.88255422145711e-07 | 174 | Ordinary 0.6599514644, sphere 0.6599510762. Source rule groups 77/195, 71/174. Destination 76/189, 70/210. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22160

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: at least one of [an 18 ms pulse interval] and [receiver-localized potassium]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -3.26583490115606e-05 | 174 | Ordinary 0.216134756, sphere 0.2161674144. Source rule groups 61/189, 46/210. Destination 68/195, 48/174. |
| Forward log loss | fail | -8.20759086826994e-05 | 174 | Ordinary 0.6240694447, sphere 0.6241515206. Source rule groups 61/189, 46/210. Destination 68/195, 48/174. |
| Reverse Brier loss | pass | 1.51194456820825e-05 | 174 | Ordinary 0.1967329491, sphere 0.1967178296. Source rule groups 68/195, 48/174. Destination 61/189, 46/210. |
| Reverse log loss | pass | 3.61369811117118e-05 | 174 | Ordinary 0.5826209574, sphere 0.5825848204. Source rule groups 68/195, 48/174. Destination 61/189, 46/210. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22165

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: at least one of [a ring topology] and [receiver-localized potassium]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -5.65377289205027e-06 | 146 | Ordinary 0.2419545994, sphere 0.2419602532. Source rule groups 70/209, 76/190. Destination 90/223, 58/146. |
| Forward log loss | fail | -1.2346664843621e-05 | 146 | Ordinary 0.6771854787, sphere 0.6771978254. Source rule groups 70/209, 76/190. Destination 90/223, 58/146. |
| Reverse Brier loss | pass | 2.53271541794664e-08 | 146 | Ordinary 0.2333697997, sphere 0.2333697744. Source rule groups 90/223, 58/146. Destination 70/209, 76/190. |
| Reverse log loss | pass | 5.26476835460699e-08 | 146 | Ordinary 0.6595801237, sphere 0.6595800711. Source rule groups 90/223, 58/146. Destination 70/209, 76/190. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22170

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: at least one of [a ring topology] and [receiver-localized potassium]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -4.64488086882042e-10 | 146 | Ordinary 0.2176079966, sphere 0.217607997. Source rule groups 56/209, 51/190. Destination 78/223, 38/146. |
| Forward log loss | fail | -1.1827621104743e-09 | 146 | Ordinary 0.6276398502, sphere 0.6276398514. Source rule groups 56/209, 51/190. Destination 78/223, 38/146. |
| Reverse Brier loss | pass | 1.49241609364581e-05 | 146 | Ordinary 0.1986383774, sphere 0.1986234532. Source rule groups 78/223, 38/146. Destination 56/209, 51/190. |
| Reverse log loss | pass | 3.48797602912621e-05 | 146 | Ordinary 0.5870268234, sphere 0.5869919437. Source rule groups 78/223, 38/146. Destination 56/209, 51/190. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22175

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: exactly one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.41376392889803e-06 | 183 | Ordinary 0.2407917908, sphere 0.2407932045. Source rule groups 77/201, 69/198. Destination 81/183, 67/186. |
| Forward log loss | fail | -3.01859021301087e-06 | 183 | Ordinary 0.6746641423, sphere 0.6746671609. Source rule groups 77/201, 69/198. Destination 81/183, 67/186. |
| Reverse Brier loss | pass | 6.04689316963114e-06 | 183 | Ordinary 0.2330201257, sphere 0.2330140788. Source rule groups 81/183, 67/186. Destination 77/201, 69/198. |
| Reverse log loss | pass | 1.26281386577665e-05 | 183 | Ordinary 0.6588269204, sphere 0.6588142922. Source rule groups 81/183, 67/186. Destination 77/201, 69/198. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22180

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: exactly one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -2.46901891640117e-05 | 183 | Ordinary 0.215319188, sphere 0.2153438782. Source rule groups 63/201, 44/198. Destination 69/183, 47/186. |
| Forward log loss | fail | -6.0428890844122e-05 | 183 | Ordinary 0.6219497555, sphere 0.6220101844. Source rule groups 63/201, 44/198. Destination 69/183, 47/186. |
| Reverse Brier loss | pass | 4.13724096418044e-05 | 183 | Ordinary 0.1966400508, sphere 0.1965986784. Source rule groups 69/183, 47/186. Destination 63/201, 44/198. |
| Reverse log loss | pass | 9.89325648589334e-05 | 183 | Ordinary 0.5822886214, sphere 0.5821896888. Source rule groups 69/183, 47/186. Destination 63/201, 44/198. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22185

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: exactly one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.07873657304025e-06 | 179 | Ordinary 0.2417875632, sphere 0.241788642. Source rule groups 72/205, 74/194. Destination 76/179, 72/190. |
| Forward log loss | fail | -2.34052063163848e-06 | 179 | Ordinary 0.6768073677, sphere 0.6768097082. Source rule groups 72/205, 74/194. Destination 76/179, 72/190. |
| Reverse Brier loss | pass | 1.83309314466529e-06 | 179 | Ordinary 0.2338047402, sphere 0.2338029071. Source rule groups 76/179, 72/190. Destination 72/205, 74/194. |
| Reverse log loss | pass | 3.78944149792559e-06 | 179 | Ordinary 0.6604772591, sphere 0.6604734696. Source rule groups 76/179, 72/190. Destination 72/205, 74/194. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22190

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: exactly one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -5.04810975235359e-06 | 179 | Ordinary 0.2179346262, sphere 0.2179396743. Source rule groups 51/205, 56/194. Destination 59/179, 57/190. |
| Forward log loss | fail | -1.29867675452422e-05 | 179 | Ordinary 0.6284964946, sphere 0.6285094814. Source rule groups 51/205, 56/194. Destination 59/179, 57/190. |
| Reverse Brier loss | pass | 2.29992132599888e-06 | 179 | Ordinary 0.1988469425, sphere 0.1988446426. Source rule groups 59/179, 57/190. Destination 51/205, 56/194. |
| Reverse log loss | pass | 5.28503462848828e-06 | 179 | Ordinary 0.587577342, sphere 0.587572057. Source rule groups 59/179, 57/190. Destination 51/205, 56/194. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22195

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: exactly one of [coupling of at least one model unit] and [a ring topology]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -3.32912820438791e-06 | 179 | Ordinary 0.2415941062, sphere 0.2415974353. Source rule groups 80/205, 66/194. Destination 72/179, 76/190. |
| Forward log loss | fail | -7.22702172362144e-06 | 179 | Ordinary 0.6763998594, sphere 0.6764070864. Source rule groups 80/205, 66/194. Destination 72/179, 76/190. |
| Reverse Brier loss | pass | 3.3448236680389e-09 | 179 | Ordinary 0.2332607808, sphere 0.2332607774. Source rule groups 72/179, 76/190. Destination 80/205, 66/194. |
| Reverse log loss | pass | 6.96054891502484e-09 | 179 | Ordinary 0.6593533478, sphere 0.6593533408. Source rule groups 72/179, 76/190. Destination 80/205, 66/194. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22200

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: exactly one of [coupling of at least one model unit] and [a ring topology]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -3.08694460512959e-06 | 179 | Ordinary 0.217793074, sphere 0.217796161. Source rule groups 58/205, 49/194. Destination 55/179, 61/190. |
| Forward log loss | fail | -7.90892697644097e-06 | 179 | Ordinary 0.6281262662, sphere 0.6281341751. Source rule groups 58/205, 49/194. Destination 55/179, 61/190. |
| Reverse Brier loss | pass | 4.77916008823076e-07 | 179 | Ordinary 0.1985556631, sphere 0.1985551852. Source rule groups 55/179, 61/190. Destination 58/205, 49/194. |
| Reverse log loss | pass | 1.10477875470139e-06 | 179 | Ordinary 0.5869107991, sphere 0.5869096943. Source rule groups 55/179, 61/190. Destination 58/205, 49/194. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22205

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: exactly one of [coupling of at least one model unit] and [receiver-localized potassium]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -9.45742604754884e-06 | 173 | Ordinary 0.2418330457, sphere 0.2418425031. Source rule groups 85/211, 61/188. Destination 70/173, 78/196. |
| Forward log loss | fail | -2.07512987430158e-05 | 173 | Ordinary 0.6769373231, sphere 0.6769580744. Source rule groups 85/211, 61/188. Destination 70/173, 78/196. |
| Reverse Brier loss | pass | 3.09430849831926e-08 | 173 | Ordinary 0.2331726741, sphere 0.2331726431. Source rule groups 70/173, 78/196. Destination 85/211, 61/188. |
| Reverse log loss | pass | 6.44675306471498e-08 | 173 | Ordinary 0.6591698849, sphere 0.6591698204. Source rule groups 70/173, 78/196. Destination 85/211, 61/188. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22210

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: exactly one of [coupling of at least one model unit] and [receiver-localized potassium]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -4.61316235869924e-05 | 173 | Ordinary 0.2183866272, sphere 0.2184327588. Source rule groups 67/211, 40/188. Destination 55/173, 61/196. |
| Forward log loss | fail | -0.000123748292098602 | 173 | Ordinary 0.6298296884, sphere 0.6299534367. Source rule groups 67/211, 40/188. Destination 55/173, 61/196. |
| Reverse Brier loss | pass | 7.28078956846456e-08 | 173 | Ordinary 0.1983036701, sphere 0.1983035972. Source rule groups 55/173, 61/196. Destination 67/211, 40/188. |
| Reverse log loss | pass | 1.69158219320842e-07 | 173 | Ordinary 0.5863286327, sphere 0.5863284636. Source rule groups 55/173, 61/196. Destination 67/211, 40/188. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22215

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: exactly one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.91770491431154e-08 | 180 | Ordinary 0.2413755162, sphere 0.2413755353. Source rule groups 71/195, 75/204. Destination 71/189, 77/180. |
| Forward log loss | fail | -4.12686168571597e-08 | 180 | Ordinary 0.6759152819, sphere 0.6759153232. Source rule groups 71/195, 75/204. Destination 71/189, 77/180. |
| Reverse Brier loss | pass | 2.40793660002958e-06 | 180 | Ordinary 0.233451974, sphere 0.2334495661. Source rule groups 71/189, 77/180. Destination 71/195, 75/204. |
| Reverse log loss | pass | 4.99918228158425e-06 | 180 | Ordinary 0.6597409255, sphere 0.6597359263. Source rule groups 71/189, 77/180. Destination 71/195, 75/204. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22220

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: exactly one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.47940456375062e-05 | 180 | Ordinary 0.2176968282, sphere 0.2177116223. Source rule groups 59/195, 48/204. Destination 60/189, 56/180. |
| Forward log loss | fail | -3.81587385531734e-05 | 180 | Ordinary 0.6279408648, sphere 0.6279790236. Source rule groups 59/195, 48/204. Destination 60/189, 56/180. |
| Reverse Brier loss | pass | 8.20623748676308e-08 | 180 | Ordinary 0.1983490246, sphere 0.1983489425. Source rule groups 60/189, 56/180. Destination 59/195, 48/204. |
| Reverse log loss | pass | 1.90417223655537e-07 | 180 | Ordinary 0.5864337075, sphere 0.5864335171. Source rule groups 60/189, 56/180. Destination 59/195, 48/204. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22225

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: exactly one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.21910746708753e-06 | 171 | Ordinary 0.2406332495, sphere 0.2406344686. Source rule groups 75/213, 71/186. Destination 59/171, 89/198. |
| Forward log loss | fail | -2.59597941343337e-06 | 171 | Ordinary 0.6743219138, sphere 0.6743245098. Source rule groups 75/213, 71/186. Destination 59/171, 89/198. |
| Reverse Brier loss | pass | 8.40126285620024e-06 | 171 | Ordinary 0.2329459355, sphere 0.2329375342. Source rule groups 59/171, 89/198. Destination 75/213, 71/186. |
| Reverse log loss | pass | 1.76179745760008e-05 | 171 | Ordinary 0.6586593245, sphere 0.6586417065. Source rule groups 59/171, 89/198. Destination 75/213, 71/186. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22230

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: exactly one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.94074473933437e-05 | 171 | Ordinary 0.2184395757, sphere 0.2184589831. Source rule groups 64/213, 43/186. Destination 52/171, 64/198. |
| Forward log loss | fail | -5.11537341594259e-05 | 171 | Ordinary 0.6298466817, sphere 0.6298978354. Source rule groups 64/213, 43/186. Destination 52/171, 64/198. |
| Reverse Brier loss | pass | 8.37309684503795e-07 | 171 | Ordinary 0.1987448272, sphere 0.1987439899. Source rule groups 52/171, 64/198. Destination 64/213, 43/186. |
| Reverse log loss | pass | 1.92955795763616e-06 | 171 | Ordinary 0.5873475047, sphere 0.5873455752. Source rule groups 52/171, 64/198. Destination 64/213, 43/186. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22235

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: exactly one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -7.17034150612972e-06 | 183 | Ordinary 0.2412621265, sphere 0.2412692968. Source rule groups 66/201, 80/198. Destination 71/183, 77/186. |
| Forward log loss | fail | -1.55681672583396e-05 | 183 | Ordinary 0.6757013655, sphere 0.6757169337. Source rule groups 66/201, 80/198. Destination 71/183, 77/186. |
| Reverse Brier loss | pass | 6.31984965887566e-07 | 183 | Ordinary 0.2328318503, sphere 0.2328312183. Source rule groups 71/183, 77/186. Destination 66/201, 80/198. |
| Reverse log loss | pass | 1.32163472410518e-06 | 183 | Ordinary 0.6584582255, sphere 0.6584569039. Source rule groups 71/183, 77/186. Destination 66/201, 80/198. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22240

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: exactly one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.56941113601261e-05 | 183 | Ordinary 0.2172068731, sphere 0.2172225673. Source rule groups 47/201, 60/198. Destination 54/183, 62/186. |
| Forward log loss | fail | -4.0051131773633e-05 | 183 | Ordinary 0.6266996217, sphere 0.6267396729. Source rule groups 47/201, 60/198. Destination 54/183, 62/186. |
| Reverse Brier loss | pass | 3.68510897752472e-06 | 183 | Ordinary 0.1978773995, sphere 0.1978737144. Source rule groups 54/183, 62/186. Destination 47/201, 60/198. |
| Reverse log loss | pass | 8.62365243137209e-06 | 183 | Ordinary 0.5853242582, sphere 0.5853156346. Source rule groups 54/183, 62/186. Destination 47/201, 60/198. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22245

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: exactly one of [an 18 ms pulse interval] and [a ring topology]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -3.60312482350356e-08 | 160 | Ordinary 0.2414227098, sphere 0.2414227458. Source rule groups 88/239, 58/160. Destination 84/209, 64/160. |
| Forward log loss | fail | -7.76305056904292e-08 | 160 | Ordinary 0.6760170153, sphere 0.676017093. Source rule groups 88/239, 58/160. Destination 84/209, 64/160. |
| Reverse Brier loss | pass | 3.02994526690803e-09 | 160 | Ordinary 0.2332861861, sphere 0.2332861831. Source rule groups 84/209, 64/160. Destination 88/239, 58/160. |
| Reverse log loss | pass | 6.30395013967444e-09 | 160 | Ordinary 0.6594062178, sphere 0.6594062115. Source rule groups 84/209, 64/160. Destination 88/239, 58/160. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22250

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: exactly one of [an 18 ms pulse interval] and [a ring topology]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.36117481561171e-06 | 160 | Ordinary 0.2177335272, sphere 0.2177348884. Source rule groups 66/239, 41/160. Destination 64/209, 52/160. |
| Forward log loss | fail | -3.4872859607793e-06 | 160 | Ordinary 0.6279660163, sphere 0.6279695036. Source rule groups 66/239, 41/160. Destination 64/209, 52/160. |
| Reverse Brier loss | pass | 9.42956455446398e-07 | 160 | Ordinary 0.1985416745, sphere 0.1985407316. Source rule groups 64/209, 52/160. Destination 66/239, 41/160. |
| Reverse log loss | pass | 2.17530395307808e-06 | 160 | Ordinary 0.5868762237, sphere 0.5868740484. Source rule groups 64/209, 52/160. Destination 66/239, 41/160. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22255

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: exactly one of [an 18 ms pulse interval] and [receiver-localized potassium]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -4.37622478130506e-06 | 144 | Ordinary 0.2418304931, sphere 0.2418348693. Source rule groups 87/223, 59/176. Destination 88/225, 60/144. |
| Forward log loss | fail | -9.56248870487286e-06 | 144 | Ordinary 0.6769128458, sphere 0.6769224083. Source rule groups 87/223, 59/176. Destination 88/225, 60/144. |
| Reverse Brier loss | pass | 8.10287824892786e-07 | 144 | Ordinary 0.2337203516, sphere 0.2337195413. Source rule groups 88/225, 60/144. Destination 87/223, 59/176. |
| Reverse log loss | pass | 1.67651374083366e-06 | 144 | Ordinary 0.6603062546, sphere 0.6603045781. Source rule groups 88/225, 60/144. Destination 87/223, 59/176. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22260

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: exactly one of [an 18 ms pulse interval] and [receiver-localized potassium]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -8.35588225545081e-06 | 144 | Ordinary 0.2171733275, sphere 0.2171816834. Source rule groups 65/223, 42/176. Destination 74/225, 42/144. |
| Forward log loss | fail | -2.13145108692858e-05 | 144 | Ordinary 0.6265760198, sphere 0.6265973343. Source rule groups 65/223, 42/176. Destination 74/225, 42/144. |
| Reverse Brier loss | pass | 3.92639473972833e-06 | 144 | Ordinary 0.1979796369, sphere 0.1979757105. Source rule groups 74/225, 42/144. Destination 65/223, 42/176. |
| Reverse log loss | pass | 9.22276712589376e-06 | 144 | Ordinary 0.5855597747, sphere 0.585550552. Source rule groups 74/225, 42/144. Destination 65/223, 42/176. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22265

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: exactly one of [a ring topology] and [receiver-localized potassium]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -2.00452055570954e-06 | 122 | Ordinary 0.2417694279, sphere 0.2417714325. Source rule groups 81/233, 65/166. Destination 100/247, 48/122. |
| Forward log loss | fail | -4.34299203211364e-06 | 122 | Ordinary 0.6767723609, sphere 0.6767767039. Source rule groups 81/233, 65/166. Destination 100/247, 48/122. |
| Reverse Brier loss | pass | 6.32018511692589e-08 | 122 | Ordinary 0.2333776348, sphere 0.2333775716. Source rule groups 100/247, 48/122. Destination 81/233, 65/166. |
| Reverse log loss | pass | 1.31445694329102e-07 | 122 | Ordinary 0.659596263, sphere 0.6595961316. Source rule groups 100/247, 48/122. Destination 81/233, 65/166. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22270

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: exactly one of [a ring topology] and [receiver-localized potassium]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -2.82273571461378e-08 | 122 | Ordinary 0.2177080859, sphere 0.2177081141. Source rule groups 62/233, 45/166. Destination 84/247, 32/122. |
| Forward log loss | fail | -7.21322322982942e-08 | 122 | Ordinary 0.6278946437, sphere 0.6278947158. Source rule groups 62/233, 45/166. Destination 84/247, 32/122. |
| Reverse Brier loss | pass | 9.71622029982688e-06 | 122 | Ordinary 0.1986139405, sphere 0.1986042243. Source rule groups 84/247, 32/122. Destination 62/233, 45/166. |
| Reverse log loss | pass | 2.28607896158861e-05 | 122 | Ordinary 0.5869960411, sphere 0.5869731803. Source rule groups 84/247, 32/122. Destination 62/233, 45/166. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).
