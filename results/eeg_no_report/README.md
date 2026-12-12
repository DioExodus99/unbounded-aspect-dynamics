# What does the EEG still distinguish when people stop reporting the face?

**An early visual response distinguished the mask delays in both tasks. A later negative response, N2, distinguished them clearly while people watched for a green ring. The spatial pattern learned from face-report trials failed to identify the same distinction reliably in a new person doing the ring task.** Measuring the same electrodes at the same time revealed a response to the stimulus conditions. Establishing that both tasks express an identical neural process remains an open question.

We reanalyzed the public condition-average EEG from Cohen, Dembski, Ortego, Steinhibler and Pitts (2024). Each person performed both tasks, in counterbalanced order. An 8.33 ms face was followed by a visual mask. Delaying the mask made the face easier to see. In the report task people indicated whether they saw a face. In the other task they watched for an occasional green ring. We analyzed the waveforms from trials without rings. The EEG had already undergone the authors' artifact processing and mask-only subtraction. [Original article](https://doi.org/10.1093/cercor/bhae415) · [Public EEG and behavior](https://osf.io/6d5av/) · [Analysis choices](../../reproducibility/eeg_no_report/PLAN.md)

## Three answers from the same people

For each person we subtracted the mean of the two short delays (17 and 33 ms) from the mean of the two long delays (67 and 83 ms). The short delays yielded face reports on 1.0% and 3.6% of face trials, versus 89.5% and 95.0% at the long delays, averaged over the later 25 participants. The table gives voltage differences in microvolts and 95% participant-level intervals. Negative values mean the voltage became more negative as the mask arrived later.

| EEG signal | Report seeing the face | Watch for a green ring | Ring task minus face-report task, paired |
|---|---:|---:|---:|
| P1, 100–140 ms | +3.31 [2.47, 4.16] | +3.02 [2.39, 3.64] | −0.30 [−1.00, 0.40] |
| N2, 250–290 ms | −0.28 [−1.56, 1.01] | **−2.88 [−4.08, −1.68]** | **−2.60 [−3.55, −1.66]** |
| P3b, 300–500 ms | **+6.28 [5.14, 7.42]** | −0.41 [−0.88, 0.06] | **−6.69 [−7.98, −5.40]** |

The early P1 increased in 25/25 people reporting the face and 23/25 watching for the ring. The data support a positive early response in each task; the paired interval leaves its exact difference uncertain. For N2, 22/25 showed a negative shift during the ring task. Comparing each person with themselves, 24/25 had a more negative shift in the ring task than in the face-report task. All 25 had a larger P3b shift in the face-report task. The authors discuss overlap with positive report-related signals as one explanation for the weak average N2 during face reporting. These data cannot identify the underlying generators. [All paired results](contrasts.tsv) · [Five-delay curves](curves.tsv) · [Participant means](participant_means.tsv)

![EEG amplitude at five mask delays, showing an early increase in both tasks, a negative N2 in the ring task and a large positive P3b in the face-report task](report_and_no_report.png)

## Can a pattern learned in one task identify the condition in the other?

For the 14 N2 electrodes, we learned the average spatial difference between easy and hard conditions in 24 people. We used this template to order the two condition averages for the remaining person. We removed the mean across electrodes from each map, so this test asks whether the *distribution across sensors* carries over. Every person took a turn outside the training sample. There are only two possible orderings, giving a 50% chance benchmark under random ordering.

| Template learned in | Tested in face-report task | Tested in ring task |
|---|---:|---:|
| Face-report task | 21/25 | **10/25** |
| Ring task | **14/25** | 15/25 |

Cross-task performance gives little support for a shared spatial pattern under this specific test. The modest ring-to-ring score also limits how much a failed transfer can tell us. Other windows, source models or single-trial analyses could answer different questions. Each prediction compared two condition averages from the same held-out person. Folds share training participants. [Transfer counts for every cohort](pattern_transfer.tsv) · [Electrode-level means](n2_channels.tsv)

## Checks and limits

- **Participant selection.** The authors used 15 people to select the windows and a further 25 to test them. We assigned the first 15 and later 25 by ascending retained recording ID. The OSF workbook used here has no explicit pilot flag. With all 40, the N2 mean shift was −3.51 µV in the ring task and −1.00 µV in the face-report task. The 15 who helped define the windows provide a sensitivity check and cannot serve as an independent replication.
- **Comparison with the paper.** Our four adjacent-delay N2 comparisons in the ring task show the same qualitative pattern as the article. The middle steps show clear changes and the two end steps show little evidence of change. Our absolute paired t values were 0.28, 4.37, 2.97 and 0.88; the article gives 0.24, 4.49, 2.82 and 0.86. The numerical discrepancy is unresolved. Our easy-minus-hard and paired task contrasts were computed directly from the archived waveforms. [Adjacent tests](adjacent_n2.tsv) · [Published results](https://doi.org/10.1093/cercor/bhae415)
- **Waveform verification.** We checked the source hashes and the saved electrode identities, timing markers and pooling definitions. We independently read the average-reference branch and compared its mean-centered N2 scalp pattern to the mastoid-reference branch. All 250 comparisons in the primary cohort agreed to within 0.000001 µV. One of 150 pilot comparisons differed. For participant 1005, ring task, 67 ms, the average-reference history points to a differently named mask source that does not specify the 67 ms shift. The primary analysis uses the mastoid-reference data. [Reference checks](reference_check.tsv) · [Reproduce](../../reproducibility/eeg_no_report/README.md)
- **Interpretation.** Mask delay is known on every trial. Removing the face report also changes what deserves attention and which decisions and movements the task requires. We have no direct report of a person's experience of the face on a ring-task trial. This comparison establishes that neural activity can distinguish these physical conditions without an overt face report. How a point of view arises, and whether the person saw a particular face, remain separate questions. The older UAD 10 Hz prestimulus analysis concerns a different signal, measured before the stimulus. [Earlier UAD alpha study](../../notes/PHASE_48_DEVELOPMENT_ALPHA.md)

[Mask-delay transfer and the N2 mean](../ion_trigger/README.md) · Phases 205,205–305,204.
