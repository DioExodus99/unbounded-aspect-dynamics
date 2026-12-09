# Phase 10058 · Can the ion’s neighborhood tell us what happens next?

A previous UAD result identified the site occupied by a sodium ion in a frozen pump structure. Joe Lewis asked to gather more information and push the two-reading method further. Here we used published molecular-dynamics trajectories to predict a future change. The balance of water and protein oxygen contacts around the sodium ion improved predictions in both held-out runs. It beat the baseline by **9.6% in mean squared probability error**, giving equal weight to the two runs. A conventional water fraction carried essentially the same information. Adding a short history, rotation and energy failed to improve the forecast consistently.

## Seven perspective questions

| Question | What it means here |
| --- | --- |
| **Who?** | Follow the sodium ion selected for the release analysis by Yasuda and colleagues in each of two simulated pump trajectories. The observations come from their simulation. UAD supplies the forecasts and evaluation. |
| **What?** | Starting with at least one nearby protein oxygen, predict whether there will be three consecutive sampled frames with zero such contacts within the next 10 ns. |
| **Where?** | At a bacterial rotary sodium pump. The authors counted water and protein oxygens within 2.5 Å of the tracked ion. The earlier site-label study used a different pump, the pig sodium–potassium ATPase. |
| **Why?** | As sodium’s surroundings change, its water and protein contacts can change before protein contact is lost. A forecasting test asks whether that tendency transfers to another run. |
| **When?** | Once per nanosecond where the present protein contact, four-nanosecond history and ten-nanosecond future were available. The two tracks span 400 and 800 ns. |
| **How?** | Fit each model on one complete trajectory, forecast the other, then reverse. The classifier only sees readings available at or before the forecast time. |
| **If?** | If an extra reading carries useful information that transfers, it should reduce error in both directions. The first reading beat the training-frequency baseline in both. No added reading passed this criterion on the primary grid. |

## What the two numerical pairs carry

Write the observation as two DNE pairs, [a ∣ b] and [c ∣ e]. Each pair can be stored on its own UAD sphere and decoded before forecasting. The following measurements describe the same instant from different angles.

| Reading | Definition |
| --- | --- |
| a · current neighborhood | Square-root sphere angle from a fully protein-coordinated reference, using water and protein oxygen contact counts W and P, with a half-count for each: atan2(√(W+0.5), √(P+0.5)). |
| b · recent change | Triangle semiperimeter for the three (P,W) points observed four, two and zero ns before the forecast. Units are oxygen counts. The three-site width from the tensor paper is applied in this plane of measurements. The source contains counts, so the inter-oxygen widths in ångströms from Phase 10057 cannot be reconstructed. |
| c · pump orientation | Observed ring rotation in degrees divided by the imposed 36° pull. |
| e · energy contrast | Sodium–protein interaction energy minus sodium–solvent interaction energy, divided by 100 kcal/mol. Both totals include the electrostatic and Lennard–Jones terms in the workbook. This contrast is distinct from a binding free energy. |

The first angle is a monotonic function of the water fraction q, with a = arcsin(√q) and q = (W+0.5)/(W+P+1). The angle and fraction rank the same snapshots in the same order. Regression on either quantity can produce slightly different probabilities. Encoding both DNE pairs on spheres, decoding them and fitting the same four inputs reproduced the plain four-input forecasts within 10⁻⁸. Adding measurements increases what is recorded. Coordinate changes by themselves supply no additional observation. [Earlier dual geometry](PHASE_10057_DUAL_TENSOR_WIDTH.md) · [Frozen protocol](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/199be95a3288a0c433f4ff825bc719aa22b0a2fa)

## Which readings helped?

Brier score is the average squared distance between the predicted probability and the eventual 0/1 outcome. Lower is better. For example, predictions of 0.8 and 0.2 for an event that occurs incur errors of 0.04 and 0.64. Each run was held out in full and preprocessing used its training partner only.

| Forecast inputs | Test run 5 | Test run 35 | Equal-run mean |
| --- | ---: | ---: | ---: |
| Predict continued contact for every case | 0.05000 | 0.07869 | 0.06434 |
| Training-run event frequency | 0.04832 | 0.07332 | 0.06082 |
| Current neighborhood, a | 0.04251 | 0.06746 | **0.05499** |
| Add recent contact width, a + b | 0.04428 | 0.06777 | 0.05603 |
| Add motor rotation, a + b + c | **0.03857** | 0.07674 | 0.05766 |
| Add energy, both full DNE pairs | 0.04286 | 0.07961 | 0.06124 |
| Same four readings, ordinary coordinates | 0.04286 | 0.07961 | 0.06124 |
| Ordinary counts, changes, rotation and energy | 0.04290 | 0.07580 | 0.05935 |

All eight rows above were specified before scoring. Three simple checks were added *after* the primary results. On those same held-out runs, the ordinary water fraction scored **0.05498**, the current protein-contact count alone scored **0.05552**, and elapsed time alone scored **0.20161**. The simple water fraction and sphere angle performed almost identically. The small difference between them does not establish a practical advantage.

**How much evidence?** At 910 eligible forecast times, 63 future windows met the endpoint. Many windows overlapped the same event. The original tracks had 16 distinct qualifying spells in total, three in run 5 and thirteen in run 35. Restricting forecasts to the fixed 10 ns grid left 93 cases and eight positive windows. On this grid the baseline scored 0.07559, the current neighborhood 0.06585, and the full pairs 0.08186. The width gave a small mean improvement on this grid, with opposite directions in the two runs. The split guards against training on neighboring frames of the same trajectory; the small number of trajectories limits generalization. [Forecasts](../results/ion_forecast/forecasts.tsv) · [All scores, including sensitivity checks](../results/ion_forecast/scores.tsv) · [Run inventory](../results/ion_forecast/inventory.tsv)

## Where this leaves the pump hypothesis

The measured endpoint is temporary loss of close protein-oxygen contact. An ion can lose and regain contact. The original research team reported a dissociation event in seven of fifty simulations. Their workbook gives complete contact and interaction-energy series for two runs selected to illustrate events. The 16 spells counted here are distinct from the original team's dissociation labels. The results support a short-term forecast in those selected trajectories. An estimate of full release, transport across a membrane, or general performance in pumps that retain their ion requires more data.

A more decisive test would score the same frozen features on trajectories chosen before the outcome, including runs without dissociation, with a separate exit label based on an ion’s passage beyond a physical boundary. Both full coordinates and contact series would allow a comparison of physical triangle widths with contact-history widths. For the original sodium–potassium pump, time-resolved electrical measurements provide a separate experimental reference at the population level. Those currents and these single-ion simulated contact histories describe different observables. [Rotary-pump source study](https://doi.org/10.1038/s42003-026-11442-y) · [Independent Na⁺/K⁺-ATPase release experiment](https://doi.org/10.1038/ncomms1673)

## Data and reproduction

Satoshi Yasuda, Masao Inoue, Kano Suzuki, Mitsunori Ikeguchi and Takeshi Murata published the simulation data on December 7, 2026. The input is Supplementary Data 1, specifically the release-track fields in Fig. 3 and Fig. 4. The accompanying code retrieves the workbook from the publisher and verifies its SHA-256 digest. The GitHub tables contain UAD's derived labels, forecasts and scores. The source authors retain credit for the underlying trajectories. [Supplementary workbook](https://static-content.springer.com/esm/art%3A10.1038%2Fs42003-026-11442-y/MediaObjects/42003_2026_11442_MOESM3_ESM.xlsx) · [Analysis script](../reproducibility/ion_forecast/forecast.py)

From the repository root with Python 3, NumPy, openpyxl and scikit-learn available, run:

```sh
OPENBLAS_NUM_THREADS=1 python -B reproducibility/ion_forecast/forecast.py --out /tmp/uad-contact-forecast
diff -ru results/ion_forecast /tmp/uad-contact-forecast
```

Use the optional argument `--workbook /path/to/workbook.xlsx` with a downloaded copy. The reported results used NumPy 2.3.5, openpyxl 3.1.5, SciPy 1.17.0 and scikit-learn 1.8.0. The output tables print nine decimals.
