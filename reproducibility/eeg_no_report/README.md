# Reanalyze the masked-face report and no-report EEG

Use Python 3.12 with numpy 2.3.5, scipy 1.17.0, pandas 2.2.3, olefile 0.47, openpyxl 3.1.5 and matplotlib 3.10.8. The cache needs roughly 1.8 GB. Run the following commands from the repository root. To use an existing download put all 40 .ehst2 files and Behavioral Results.xlsx in the cache using the original filenames, then omit the download flag.

~~~sh
python reproducibility/eeg_no_report/analyze.py /tmp/cohen_eeg --download
python reproducibility/eeg_no_report/check.py /tmp/cohen_eeg
python reproducibility/eeg_no_report/figure.py
~~~

[Study files and SHA-256 hashes](sources.tsv) · [Retrospective analysis design](PLAN.md) · [OSF](https://osf.io/6d5av/) · [Findings](../../results/eeg_no_report/README.md)

## Signal construction

The input is each participant's BrainVision Analyzer history, an OLE container. For each task and mask delay, read the cached mask-subtracted Data stream with a name ending in m_ref_sub_mask. The authors have already processed the continuous EEG, rejected artifacts and averaged the clean face trials. The waveforms have 1,300 time samples at 2 ms spacing, with float32 channels multiplexed within samples. Decode the pooling node's channel labels and sampling interval. Verify the subtraction's second source names the task- and delay-matched mask and check the electrode list against each saved component's pooling description. The edited Time 0 marker at zero-based sample 650 identifies face onset. The segmentation reference marker corresponds to the later mask. Average over electrodes and over samples at both endpoints of the published time windows. No single-trial classifier, source reconstruction or new artifact rejection is performed here.

Report-task and ring-task records are paired by participant. Use equal weights for the two long delays and two short delays and one vote per participant. Confidence intervals use the t distribution across people, without multiple-comparison adjustment. The exploratory spatial template averages the source-task contrast maps over the training people, removing the mean across the 14 channels for each person. The two possible target-task orderings are tested in a held-out participant. The verification script rebuilds the four transfer counts with explicit held-out loops, checks the paired intervals against a second implementation and reads the alternate reference waveforms. Waveform summaries and all reference checks are written under results/eeg_no_report.

The workbook names the middle behavioral delay SOA 49, corresponding to the nominal 50 ms condition in the article and the EEG analysis. Participant 1056 lacks that ring-hit value. Only this behavioral cell is omitted. The no-report behavioral worksheet measures responses to ring targets. Its values cannot label subjective face perception. Only derived numerical data and the generated plot are deposited here.
