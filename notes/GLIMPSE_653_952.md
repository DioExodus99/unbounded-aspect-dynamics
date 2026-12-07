# From noticing a flash to identifying its features

**All 20 masked-word observers were better at locating a word than judging its letter case when they reported only a glimpse.** The difference persisted when each observer’s trials were restricted to contrast and masking delays shared by both tasks. A second human experiment found that people who reported seeing a striped target could usually identify its tilt. On reported-unseen trials, tilt choices still carried a little information. A five-person EEG pilot tested whether stronger coordination between posterior scalp signals accompanied the seen reports. The results depended on the recording comparison.

[300 individual phase reports](glimpse/) · [All DNE results](../results/glimpse/comparisons.tsv) · [Protocol recorded before scoring](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/fd9151ed5704b8556067aa4714992339a2994aac)

![Two human behavioral comparisons, posterior EEG contrasts, and an assistant's location and tilt decisions](../results/glimpse/glimpse_results.png)

The upper plots show individual observers as thin lines and their mean as a thick line. The EEG panel uses the same 50 trial pairs for both recording comparisons. The assistant panel has 12 items per amplitude. Level zero contains only noise.

## When did a glimpse carry identifiable detail?

Kiefer, Frühauf and Kammer asked observers to choose a time interval and then rate what they had seen. One task asked which interval contained a word. Another asked which contained the uppercase word. The four-level scale distinguished no impression, a glimpse, some identifiable detail and the clearest impression. The earlier series pooled trials. Here each of the 20 retained observers receives equal weight. [Study](https://doi.org/10.1371/journal.pone.0292438) · [Trial data](https://osf.io/bgezw/) · [Earlier pooled rates](ASSISTANT_HUMAN_353_652.md)

| Phases | Left reading | Right reading | Mean paired difference, percentage points |
| --- | --- | --- | ---: |
| 653–672 | Locate word given glimpse, 89.3% | Identify uppercase interval given glimpse, 61.0% | +28.2 [23.2, 33.2] |
| 673–692 | Locate word given glimpse at shared settings, 94.4% | Identify uppercase interval given glimpse at shared settings, 61.3% | +33.1 [28.8, 37.5] |
| 693–712 | Identify uppercase interval with reported detail at shared settings, 84.7% | Identify uppercase interval with a glimpse at shared settings, 63.5% | +21.2 [15.9, 26.7] |
| 713–732 | Glimpse among correct word detections, 31.4% | Glimpse among incorrect word detections, 19.8% | +11.6 [4.8, 17.8] |
| 733–752 | Glimpse among correct letter-case decisions, 20.5% | Glimpse among incorrect letter-case decisions, 43.2% | −22.7 [−28.7, −17.0] |

Shared settings means the same observer, physical contrast and target-to-mask onset delay. For each setting we averaged each condition’s accuracy and weighted both rates by the smaller cell count. The match changes which trials are represented, which helps explain why the matched rates differ from the all-trial rates. The intervals resample paired observers 10,000 times. The same observers appear throughout this table. Task blocks, instructions and stimuli differed. The uppercase decision tests one visual feature and gives no word-reading or comprehension score. [Participant-level estimates and counts](../results/glimpse/comparisons.tsv) · [Summary and intervals](../results/glimpse/human_summaries.tsv)

## How much does a report of “unseen” tell us about the next answer?

In the second dataset the stimuli were oriented gratings. People chose the tilt first, then reported whether they saw the grating. We used matched EEG markers and behavioral logs from the first 20 development identifiers in the repository’s existing alignment. Of these, 19 had both report conditions. Participant 26 supplied two usable present/unseen trials, neither a present/seen trial nor an eligible absent trial. Four phase reports retain the missing comparisons. The 7,445 eligible present trials and 3,722 absent trials came from error-free experimental records with valid visibility responses. [Original study](https://doi.org/10.1038/s41598-025-92490-y) · [EEG to behavior alignment](PHASE_352_BEHAVIOR_EEG_ALIGNMENT.md) · [Participant 26](glimpse/PHASE_768.md)

| Phases | Left reading | Right reading | Paired difference, percentage points |
| --- | --- | --- | ---: |
| 753–772 | Correct tilt when seen, 96.0% | Correct tilt when unseen, 53.0% | +43.0 [40.9, 45.0] |
| 773–792 | Correct tilt when seen at matched settings, 95.3% | Correct tilt when unseen at matched settings, 53.2% | +42.1 [39.5, 44.6] |
| 793–812 | Reported seen on present trials, 49.6% | Reported seen on absent trials, 5.9% | +43.8 [36.8, 50.7] |
| 813–832 | Correct on left-tilted unseen targets, 53.0% | Correct on right-tilted unseen targets, 53.0% | +0.1 [−3.2, 3.8] |

The tilt accuracy gap remained after matching on session, block, physical contrast and actual tilt. Giving the two tilt directions equal weight within person gave **53.0% balanced accuracy** on reported-unseen trials, with a descriptive observer-bootstrap interval of **51.5–54.8%**. Fourteen of 19 people scored above 50%. This is a small group-level signal in forced choices. A particular correct response can still be a guess. Reporting thresholds and partial perception are possible explanations. The original authors also reported a modest above-chance unseen effect in their sample. [Balanced accuracy](../results/glimpse/unseen_balanced_accuracy.tsv) · [Original findings](https://doi.org/10.1038/s41598-025-92490-y)

## Does a correct decision require stronger posterior EEG coordination?

The five-person pilot asked a narrower question. For each observer we sampled 20 pairs of physically matched target-present trials. Both tilts were identified correctly, and exactly one member of each pair was reported seen. This holds objective success constant. We read the recorded voltage directly from the public BrainVision files. After joint artifact screening, **50 of 100 pairs** survived, with **19, 11, 14, 5 and 1** pairs in participants 10–14. Equal-person and equal-trial averages would therefore weight very different evidence. [Recording and trial manifest](../reproducibility/glimpse/epoch_manifest.tsv) · [Public EEG](https://openneuro.org/datasets/ds005273/versions/1.0.0)

| Window from target marker | Posterior voltage difference, µV | Frontal voltage difference, µV | Difference in left–right posterior correlation | Eye-channel RMS difference, µV |
| --- | ---: | ---: | ---: | ---: |
| −100 to 0 ms | +0.28 | +0.99 | −0.094 | −0.82 |
| 100 to 250 ms | +2.63 | +2.68 | −0.059 | −0.85 |
| 300 to 500 ms | −1.81 | −0.42 | −0.084 | +0.56 |

Each number is the equal-person mean of seen minus unseen. At 100–250 ms, correlations averaged 0.653 when seen and 0.712 when unseen. All five observers had a negative difference, although one supplied a single pair. A difference of −0.094 was already present before the target in the five-person mean. Subtracting that pretarget difference changed the early contrast to +0.035. Excluding the single-pair observer changed the pretarget-adjusted contrast again, to −0.050.

We also repeated the correlation analysis using local voltage differences on each side, O1 minus PO7 and O2 minus PO8. This post hoc check removes a common recording reference and measures a different spatial signal. The early seen-minus-unseen estimate fell in magnitude to −0.009. Eye activity, shared electrical sources, filtering, masking and trial selection can all affect these measurements. This pilot gives no reliable onset or direction for a visibility-specific increase in coordination. It measures scalp voltage. Cellular energy, ion flow and causal interactions were outside the recordings analyzed here. [All EEG comparisons](../results/glimpse/human_summaries.tsv) · [Reference and pretarget checks for each observer](../results/glimpse/eeg_reference_check.tsv)

## What could the assistant recover from a noisy pattern?

The assistant received 60 newly generated pairs of grayscale patches. One patch at each nonzero amplitude contained a tilted grating. Each response named a side and a tilt. The assistant’s answers were committed before scoring. A fixed sine/cosine image filter also answered both questions from the displayed pixels. The filter knew the generating pattern’s frequency and envelope. Each nonzero amplitude had three instances of every side-by-tilt combination. [Frozen decisions](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/08483f6c957947dd30e175b104e8f0dbeb65d693) · [Image generator](../reproducibility/glimpse/stimuli.py) · [First display](../results/glimpse/sheet_1.png)

| Added signal amplitude, gray levels | Assistant side | Assistant tilt | Both correct | Filter side | Filter tilt |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0, noise only | 3/12 | 6/12 | 1/12 | 9/12 | 9/12 |
| 7 | 8/12 | 6/12 | 4/12 | 12/12 | 11/12 |
| 14 | 11/12 | 10/12 | 10/12 | 12/12 | 12/12 |
| 28 | 12/12 | 12/12 | 12/12 | 12/12 | 12/12 |
| 56 | 12/12 | 12/12 | 12/12 | 12/12 | 12/12 |

Noise-only matches are agreements with arbitrary balanced labels. At the weakest real signal the filter recovered side on every item and tilt on 11, so the pixels contained information the assistant often missed. Both systems reached the same answers for all 24 stronger items. Shared success identifies a capacity for stimulus discrimination. The human experiments used flashed or masked displays with visibility reports, while the assistant viewed static sheets and gave forced choices. The data supply no common exposure duration, psychophysical threshold or assistant first-person report. [Scores by amplitude](../results/glimpse/assistant_by_amplitude.tsv)

## What the DNE calculation preserves

Each phase defines the left and right readings in its own units. For the physically matched human word task the decoded mean is **[0.94416 ∣ 0.61279]**. Applying the Phase 52 encoding to the right coordinate gives a positive value. The scorer checks that the logarithm of the geometric mean of the encoded values recovers the mean right reading. The coordinates can distinguish locating a stimulus from identifying a feature, and a seen report from a correct tilt decision. They do not supply an experience measure for a system that gave no such report. [Phase 52 definition](PHASE_52_DUAL_NUMERICAL_EQUIVALENCY.md) · [Encoded and decoded results](../results/glimpse/human_summaries.tsv)

This series consists of 300 numbered comparisons, using two prior human datasets and one new assistant run. The five EEG observers are part of the grating study. A new participant sample would be needed to establish how far the behavioral patterns generalize. Testing whether a neural interaction causes a change in reported content would also require a design that changes the interaction while controlling the stimulus, task and report. [Methods and reproduction](../reproducibility/glimpse/README.md)
