# Phase 82 — What can we say about consciousness now?

By *consciousness* here we mean having an experience from one’s own point of view. A person seeing a face has both a capacity for experience and a particular experience with content. The clearest result concerns the content. Changing activity in a particular circuit could change how the same face looked while the person continued looking and describing it. That supports the idea that ongoing, organized neural activity shapes what a person experiences. What gives a person the capacity to experience anything in the first place is still open. [Causal comparison](PHASE_81_CAUSAL_FACE_CONTENT.md)

## What survived the ten phases?

| Question | Finding | What remains open |
|---|---|---|
| Is acting on information the same as remembering it? | In healthy N2 sleep, 69/85 replies correctly classified the spoken item. In 13 of those 69 cases the person later gave a definite denial of hearing it. | Guessing can produce correct replies. Later memory can fail or lead to a false endorsement. The exact experience on each trial is unknown. [Live decisions](PHASE_74_WORD_DECISIONS.md) · [Same-item judgements](PHASE_75_ITEM_MEMORY.md) |
| Is an unusual signal a general marker? | The four-feature pre-cue EEG distance added no reliable accuracy for predicting motor replies within or across the two sleep groups. | Other definitions, post-cue dynamics and experience-specific outcomes remain untested here. [Anomaly test](PHASE_76_EEG_ANOMALY.md) · [Transfer](PHASE_77_TRANSFER.md) |
| Does the brain retain information about content when no immediate report is required? | Occipital patterns distinguished visible animals from objects at 93.3% mean accuracy while people counted disks. | This decodes aggregated stimulus-category patterns. Sensory encoding, task demands and subjective perception remain partly entangled. [Report manipulation](PHASE_78_REPORT_AMPLITUDE.md) · [Visibility transfer](PHASE_79_VISIBILITY_TRANSFER.md) · [Content](PHASE_80_CONTENT.md) |
| Does changing neural activity change what someone experiences? | One person reported a face distortion on 7/7 selected-site trials and 0/4 sham trials. A small overlapping series also found face-related changes with right-sided stimulation. | Which features of a local or distributed process support experience in general? [Intervention](PHASE_81_CAUSAL_FACE_CONTENT.md) |

A stable physical core and time-varying activity could coexist. To choose between a necessary core, a particular network process, or a hybrid, each account must predict a circumstance in which the others expect a different outcome. These data supply a causal example about content. They establish neither a unique core nor a requirement for the entire neural network to participate in every experience.

## Computing the two readings

Use the [project’s dual numerical equivalency](PHASE_52_DUAL_NUMERICAL_EQUIVALENCY.md) to give each of the 1,741 presented items in healthy N2 sleep two binary readings: a correct live response and an endorsement of hearing the item in the later test. In direct coordinates, add corresponding entries and divide by the number of items. The result is

$$
[69/1741 \mid 998/1741] = [0.03963 \mid 0.57323].
$$

In the project’s positive-second-coordinate representation this is $[0.03963\mid 2^{0.57323}]=[0.03963\mid 1.48785]$. The first value includes all opportunities, including silent ones. The second includes endorsements of hearing the item either in a dream or from outside. Neither is a fraction of time conscious, and the two marginal rates alone lose the overlap. The full joint table is retained in [Phase 75](PHASE_75_ITEM_MEMORY.md).

## What can behavior alone identify?

Let $a$ be balanced accuracy among the people who responded to both item classes. Suppose one route to an answer scores at most $b$, a second route at most 1, and the second contributes fraction $q$ under the same person-and-class weighting. Then $a\le(1-q)b+q$, giving

$$
q\ge\max\left(0,\frac{a-b}{1-b}\right).
$$

| Assumed ceiling for the first route | Healthy, observed accuracy .819 | Narcolepsy, observed accuracy .666 |
|---|---:|---:|
| .50 | At least .638 | At least .332 |
| .70 | At least .396 | Lower bound 0 |

These bounds apply to the weighted mixture of replies. The ceiling is an assumption. A route doing better than guessing could include automatic processing. Without any constraints connecting an experience label to response or memory, its prevalence is mathematically unidentified. For any proposed prevalence $p$ between zero and one, allocate proportion $p$ of each observed response–memory cell to experience and the rest to its absence. All twelve observed cell totals stay exactly the same. This construction shows why we need independent assumptions about how a report arises. It does not establish that all prevalences are equally plausible. [Code](../reproducibility/phase82_experience_bounds.py) · [Calculated pairs, bounds and numerical checks](../results/phase82_experience_bounds.json)

## The next test that would discriminate between explanations

Hold the picture physically identical while perception can switch, for example with an ambiguous drawing. First establish within each person that both interpretations occur. Vary a separate cue’s rarity independently of the image. On randomly selected trials, ask which interpretation the person just saw **after** the neural measurement window. Counterbalance the response buttons and later test memory with matched foils. Keep no-probe trials available for task controls and leave their percept labels unknown. Random probes still require participants to prepare for a possible report.

Train on one subset of people, then compare predictions on new people after fixed, separate personal calibration. A surprise account predicts a response to cue rarity even when the reported interpretation stays the same. A content account predicts which interpretation was reported at fixed input and cue rarity, across button mappings. A memory account predicts later recognition beyond the immediate report. If the report categories, movements or timing cannot be distinguished reliably, the comparison is inconclusive. Even successful prediction would identify a marker of reported content. Determining whether a mechanism is necessary for having any experience would require a separate causal test.

## Reproduce this series

Use Python 3.11 or newer with NumPy, pandas, SciPy and scikit-learn. Fetch the five CSV files from the [sleep study](https://osf.io/gbtjd/) and the four ZIP files from the [waking vision study](https://osf.io/8zg6b/). Names and SHA-256 digests are in the [Phase 73 loader](../reproducibility/phase73_sleep_windows.py). Run each Phase 73–80 script with the directory containing those files, for example `python reproducibility/phase78_report_amplitude.py /path/to/data`. Phases 81 and 82 run without arguments. Phase 81 uses the published counts, and Phase 82 reads the checked-in Phase 74 and 75 results. The [index](../PHASE_INDEX.md) links each report to its calculation and output.
