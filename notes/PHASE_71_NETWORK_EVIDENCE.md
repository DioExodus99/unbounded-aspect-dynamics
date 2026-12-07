# Phase 71 — What did ten phases establish about a network core?

Joe Lewis asked whether conscious experience could be an activity of the neural network as a whole. The available data let us measure the repeatability of scalp responses and predict reports in people held out of model fitting. They do not locate a core, establish whether the entire network is necessary, or determine why an experience belongs to one person.

| Evidence | Result | What it leaves open |
|---|---|---|
| Pulse detection under sedation, 13 recordings / 8 people | Only 1 of 25 recording–area detections present in either half appeared in both. At the original threshold, only one recording had a measurable order. | Which brain regions exchanged signals, and whether a reliably measured order distinguishes experiences at equal spread. |
| Natural N2 sleep, independent home and laboratory cohorts | Successive-second alpha timing failed to improve probability forecasts of recall in either cohort. | Whether a different temporal feature, more electrodes, or stimulation close to awakening would help. |
| N2 awakening report audit, 261 reports / 36 people | Fifty reports indicated an experience without recoverable content. | Which earlier experiences went entirely unremembered. |

Using the project's direct dual numerical convention, take the first coordinate as the home reduction in Brier error from adding timing and the second as the external laboratory reduction. The pair is $[-0.004499\mid-0.009097]$. A positive coordinate would mean better probability forecasts. The two cohorts used different report procedures. The pair preserves both estimates and should not be averaged into a scale of consciousness.

## A discriminating next test

Use an independent pulse-EEG cohort with immediate reports during the same sleep stage. Retain the three report categories separately. For the primary outcome compare any reported experience (including experience without recalled content) with explicit reports of none. Test recalled content separately. Require detectable and repeatable responses at two or more sites before interpreting order. Record how many awakenings fail this criterion in each category. Use sham or sensory controls to estimate how much sound and scalp stimulation contribute.

Within people, compare awakenings with the same gross spread. Fix both models on separate development data. One model uses spread and responding sites, and the other adds duration and relative order. For each new participant calculate the difference in average Brier error using eligible matched awakenings. A positive difference favors the temporal model. A useful result would combine repeatable responses, comparable timing and improved predictions for new people. Even then it would establish an association with reports.

## How many independent people would that comparison need?

An illustrative two-sided exact sign test at the 5% level, with one independent, non-tied model comparison per person, gives the following first sample sizes reaching 80% power. The assumed improvement fractions are design scenarios, not estimates from the pilot.

| Assumed share of people benefiting | Non-tied people required | Positive differences needed for upper-tail rejection | Power |
|---:|---:|---:|---:|
| 65% | 90 | 55 | 81.2% |
| 70% | 49 | 32 | 81.0% |
| 75% | 30 | 21 | 80.3% |

Recruitment would need to allow for unreadable recordings, ties and participants who never supply both report types at comparable spread. Repeating thousands of pulses in one person cannot supply the independent people assumed in this calculation. This is a design calculation for a future test.

[Exact calculation and dual readings](../results/phase71_evidence_balance.json) · [Code](../reproducibility/phase71_evidence_balance.py) · [Phase index](../PHASE_INDEX.md)

## Open hypothesis — Could an anomaly help us recognize conscious experience?

Joe Lewis proposed retaining this possibility. One testable version is that a person's brain activity sometimes departs from their usual pattern in the same sleep stage, and that the size of the departure helps identify awakenings followed by a report of experience. The exact waveform could vary on each occasion. The relationship between the departure and the report is what would need to recur.

For example, estimate how often one scalp area responds before another in separate baseline recordings from the same person. Fix the scoring rule before examining the test reports. Then compare unusual response orders across matched awakenings, keeping reports of experience without recalled content identifiable. Count both unusual sequences followed by a report of none and ordinary sequences followed by a report of experience. Check whether the anomaly score improves held-out predictions beyond response spread, arousal and recording quality. If the same departures occur just as often before both kinds of report, that finding would weigh against this particular marker.

Phases 62–71 did not test this hypothesis. The low overlap in Phase 63 leaves genuine variability and measurement noise as possible explanations. Even a reliable association would leave open whether the anomaly reflects experience itself, a transition in brain state, or the ability to remember and report it.
