# Phase 61 — Does response order add information about dream reports?

Joe Lewis proposed that a person's conscious experience might depend on how their neural network acts as a whole. [Phase 60](PHASE_60_DISTRIBUTED_NETWORK.md) asked whether the order of responses after a pulse helps distinguish reported experiences when its spread is comparable. This pilot tests the closest directly measurable version using scalp EEG in volunteers under propofol. Its endpoint is a later report of any experience. Dream content, the exact locations of brain sources and the presence of unremembered experience are outside the measurement.

## What the pilot found

Across 416 pulse windows from 13 recordings, only one recording had a detectable order between two or more scalp areas. Neither of the two no-experience recordings did. In the one person who reported an experience on one awakening and no experience on another, neither recording crossed the response threshold at any of the six areas. This is a limit of the measurement. A zero here means that no area met the chosen EEG rule.

| Number of responding scalp areas | Experience reports | No-experience reports | Could response order distinguish reports at this spread? |
|---:|---:|---:|---|
| 0 | 6 | 1 | No pair to order |
| 1 | 4 | 1 | No pair to order |
| 3 | 1 | 0 | One sequence, one report category |

| Predictors | Held-out mean Brier error |
|---|---:|
| Number of responding areas | 0.189737 |
| Number and identity of areas | 0.195448 |
| Number, identity and pairwise order | 0.195764 |

The dual reading is $[-0.006027\mid-0.000315]$. Adding order did not improve held-out prediction with this method. Neither shared spread value contained an observable order. Consequently these recordings could not decide whether different sequences at the same spread are associated with different reports. The small differences in error warrant no population-level inference. [Scoring plan committed before computing results](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/152bac1a56bbfc7bd69345a38b15bdbb0f352280) · [Computed values and input-window digests](../results/phase61_response_order.json)

## Data and inclusion

Bajwa and colleagues attempted 52 awakenings in 20 people. They classified 24 reports as experience, five as no experience and 23 as uninformative. They reported that their perturbational complexity measure fell under sedation. Within sedation, their three-category test found no clear association with experience reports (p = 0.590). The evoked recordings ended before a final resting recording and interview. [Paper](https://doi.org/10.1038/s41598-025-12695-z) · [OpenNeuro release 1.0.0](https://doi.org/10.18112/openneuro.ds005620.v1.0.0)

The release provides pulse markers and EEG files. The public analysis scripts list report groups for some runs. I matched participant and run across the TMS and resting lists, required an existing pulse recording, excluded any run the public participant table flagged after preprocessing, and required the last pulse to precede the recorded start of the same run's final resting recording. Some time stamps were identical across acquisitions. Those runs could not establish the order of events and were excluded. An unlisted or unmatched run has no inferred report. The two author scripts come from the same laboratory and do not independently validate the interviews. [TMS report groups](https://github.com/SugarLab/Anesthesia_PCI_Cont/blob/c3181cffdad638b88c0be249e6fbc692c2b8a01c/Statistical%20analysis/itpc_histogram_median_plot.py) · [Resting report lists](https://github.com/SugarLab/Anesthesia_PCI_Cont/blob/c3181cffdad638b88c0be249e6fbc692c2b8a01c/Anesthesia%20script%20scores/Plots/CZ_average_PSD_experience_vs_no.py) · [Public recording metadata](https://github.com/OpenNeuroDatasets/ds005620/tree/1.0.0)

Of the 25 entries in the TMS groups, 23 had a matching resting group. Six of those lacked a matching pulse recording, one had a quality flag, and three had incompatible timestamps. The resulting [cohort](../results/phase61_included_runs.tsv) contains 13 recordings from eight people, with 11 experience reports and two no-experience reports. Only one person contributed both report types. The last marked pulse preceded the start of the final resting recording by 50–291 seconds, before the subsequent interview. A difference in signal at this time could reflect sedation depth, responsiveness, stimulus sensation, or memory. The recorded timing cannot establish when an experience occurred.

## Analysis specified before computing the scores

1. Use the last 32 pulse markers in each included run with an available window from 240 ms before to 260 ms after the pulse. At 5 kHz this yields 2,500 samples per channel per pulse. Apply each channel's gain, average in 20 ms bins, subtract the median across good scalp channels in each bin, and take the median of four specified sensors in each of six scalp areas (front, central and back on either side).
2. For each area and pulse, subtract its median voltage over the ten bins from −240 to −40 ms. Examine ten bins from 60 to 260 ms. Mark the first of two consecutive bins in which at least 23 of the 32 responses have the same sign in each bin and the sign agrees across bins. This is a fixed detection rule. Its timestamp measures a detectable voltage pattern at the scalp. The stimulation click, scalp sensation, muscle response, volume conduction and the choice of reference can affect it.
3. Compare three fixed ridge logistic regression models. The first uses the number of responding areas divided by six. The second also uses which areas responded. The third additionally uses the relative order of each pair of responding areas, with zero for ties or unavailable pairs. Comparing models two and three isolates the extra pairwise features. An improvement over the first model alone can also come from knowing which areas responded.
4. Hold out every recording of one person at a time. Give each training person total weight one, fix the regularization in advance (C = 1), and predict the held-out reports. Compute the mean squared error of the probabilities (Brier score) within each held-out person, then average equally across people. A lower error is better. Also count how many different spread values actually contain both report types. With so few negative reports, these are exploratory estimates.

For the project's direct dual-reading convention, define the pair as the Brier error of the spread-only model minus the full model, and the Brier error of the spread-and-sites model minus the full model. Positive entries favor adding the features. Neither coordinate measures the amount of consciousness. [Calculation code](../reproducibility/phase61_response_order.py)

To reproduce, obtain OpenNeuro ds005620 version 1.0.0 with the BrainVision header and binary files for the included runs. From the UAD repository run the command below.

```sh
python reproducibility/phase61_response_order.py /path/to/ds005620
```

The analysis uses Python, NumPy and scikit-learn. The scores are a secondary analysis of public data. The inclusion rules used published labels and the analysis plan was written after reading the papers.


## What would make a stronger test possible?

In a natural NREM sleep study of six people, Nieminen and colleagues compared the last 30 seconds before awakening. They reported a median duration of the pulse-locked alpha response of 190 ms before experience reports and 159 ms before no-experience reports. Their control using earlier pulses found no significant difference. Those results concern response duration. Duration can differ even if the same areas respond in the same order. The raw sleep data were described as available by request in a later analysis. [Sleep study, Figures 2 and 4](https://doi.org/10.1038/srep30932) · [Later data availability statement](https://doi.org/10.1038/s41467-022-28451-0)

The next direct comparison needs repeated awakenings close to the pulse recordings, with both reports represented at the same spread and at least two reliably distinguishable responses in each recording. Establish that the response order can be measured reproducibly on separate pulse subsets before testing whether it predicts a person's report. Scalp responses also need sensory controls or source-resolved recordings before they can be interpreted as signals passing between specific brain regions.
