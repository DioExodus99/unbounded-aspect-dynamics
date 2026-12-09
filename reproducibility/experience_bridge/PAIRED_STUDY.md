# A prospective same-trial test of local hydration and sensory reports

**Primary question.** At a fixed NaCl dose and carrier, does an independently validated high-versus-low local hydration-exchange state predict a high sensory rating within the same participant, and does the additional variable improve prediction in held-out people? The threshold, anatomical and temporal scope, eligible conditions, effect size of interest and analysis need to be fixed before collecting the confirmatory reports. A taste-specific result can answer a question about sensory content. Extending it to dreaming, visual experience or consciousness in general requires separate evidence.

## Establish what the sensor measures first

1. Write down the measurement target, such as the exchange statistic, site and observation window. The previous simulation counted named waters leaving and entering a 3.2 Å shell and directional cone between two frames. A measurement of concentration, relaxation or voltage needs an independently validated connection to that statistic before it can bear its name.
2. In a blinded physical validation set, vary the proposed source of exchange variation within fixed bulk concentration. Quantify whether the readout distinguishes the states over its relevant range, its reliability across repeated preparations, and its sensitivity to temperature, composition and time averaging. A bulk aliquot assay identifies a bulk property. A local physiological mechanism requires evidence that the intended site's exchange was measured or that a validated local surrogate transports there. The feasibility of that measurement is an unresolved part of the project.
3. Before confirmatory use, choose the high/low cutoffs on separate calibration data. Measure classification error, cross-sensitivity, reproducibility and attainable within-condition variation. Power the confirmatory design for a chosen smallest meaningful effect using those measured errors and subject heterogeneity. The illustrative simulation's 32 people, 32 trials and idealized effect are inputs, not a validated sample-size recommendation.

## Paired observations and controls

Use a reviewed sensory research design with blinded condition labels and randomized, counterbalanced order wherever appropriate. On each trial record the independent physical signal before the person's rating, the actual dose and carrier, trial ID, participant ID, and prespecified nuisance strata such as presentation block. An electrical readout, if separately acquired, can be a secondary intermediate measure. An instrument readout from an unrelated sample or trajectory cannot be joined by matching values or row numbers. Publish aggregate or appropriately de-identified results under applicable consent.

Estimate the primary within-stratum risk difference with person-by-condition fixed strata. The included estimator centers both variables within each person × dose × carrier × nuisance stratum and weights by remaining exposure information. Without variation within strata, the coefficient is unidentified. Use a participant-cluster interval, leave-one-participant analysis, and a within-stratum label-permutation diagnostic (exchangeability within that stratum is required). Separately compare held-out-person Brier error for a model using only the recorded conditions versus a model adding the physical measurement. The forecast comparison measures transfer and can answer a different question from the adjusted coefficient.

Predefine measurement exclusions, missing-pair handling and report the evaluable coverage. Prespecify trial order, adaptation, nuisance measurements and any appropriate time-series-aware null if exchangeability fails. Preserve the continuous physical readout and continuous rating for a separate sensitivity analysis. Sham or blinded identical-preparation repeats, certified sensor-negative controls and an independent cohort check for measurement and expectation artifacts. The dose-response contrast is a positive control for the sensory task.

## What would change our conclusion?

- **Support for a limited predictive relationship.** A positive adjusted effect with a prespecified interval excluding zero, improved held-out forecasts, adequate calibration and controls, and an independent repeat support the claim for that sensory setting.
- **Evidence against an effect of the proposed size.** If the instrument is validated, the design is informative and the entire interval falls inside a preregistered equivalence margin, report the excluded size. The tool includes ±10 percentage points as an explicit illustrative margin. A narrow interval near zero and a wide interval crossing zero lead to different conclusions.
- **An unresolved question.** Missing local measurements, little within-condition variation, weak coverage or strong sensitivity to timing/confounding prevent a mechanistic conclusion. Conditional association alone cannot establish causation. A causal extension requires an independently justified intervention affecting hydration and controls for other sensory changes it introduces.

## Run the analysis

One CSV row per human trial, with columns `person,trial,dose,carrier,nuisance,hydration_high,report_high`. IDs are stable within the study. Use 0 or 1 for validated binary measurements and an empty field for a missing value. The analysis rejects duplicate participant/trial rows and counts incomplete pairs. The two-person prerequisite protects computation of cluster variation; useful statistical precision requires study-specific planning. The program cannot validate an instrument or establish whether a column represents the intended physical quantity.

```sh
python reproducibility/experience_bridge/paired_study.py --demo
python reproducibility/experience_bridge/paired_study.py --csv paired_observations.csv
```

The demo includes a common-cause model, a planted hydration effect and a completely missing assay. Only the demo and the separate simulation grid were run for this release. No new human intervention or local hydration measurement was performed. [Numbered known-truth tests](../../results/experience_bridge/browse/phases_26173.md#phase-26176) · [Simulation sensitivity](../../results/experience_bridge/design_sensitivity.tsv)
