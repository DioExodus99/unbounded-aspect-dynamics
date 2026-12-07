# Phase 96 — Does the order of EEG activity anticipate a report?

Does the order of EEG power changes help identify an approaching perceptual report beyond the power values present? We analyzed new samples from Drew et al.’s independent rivalry and replay experiment. The authors’ public EEG.zip (1,172,307,968 bytes) matches its OSF SHA-256 but ends inside a compressed file, before its ZIP directory. Six recordings outside the authors’ discarded folder have complete signal, header and marker files. The reader checks each complete member’s original length and CRC. The following analysis is a six-person pilot on accessible recordings. [Public recordings and preprocessing information](https://osf.io/aksh3/) · [Authors’ method and markers](https://osf.io/xcdqp/) · [Study](https://doi.org/10.1111/ejn.15554)

Within reported pure-color periods lasting 3.3–15 s and ending with a changed pure or mixed report, we paired a window 2.3–1.3 s before that report with one 1.1–0.1 s before it. In replay we anchored on the participant’s report too. Both windows had to pass the same 150 µV peak-to-peak screen on cortical and eye channels. We removed the authors’ listed bad channels and used a mean-mastoid reference. This automated analysis differs from the authors’ manual artifact review. It included 222/229 candidate pairs during rivalry and 218/222 during replay.

For each 1 s window, we computed log power in adjacent 500 ms Hann-windowed bins after linear detrending. We used frontal-midline theta (6 Hz) and parieto-occipital alpha (8, 10 and 12 Hz). The baseline was given each band’s two-bin mean and absolute difference. For two bins these specify both values without their order. Both models had the same eye-activity level and signed eye change. The expanded model also learned whether each brain band rose or fell. Scalp features do not give the firing order of individual neurons or directly measure energy use.

We trained logistic models on rivalry data, holding out the entire test person in both tasks and fitting scaling only on training data. Training participants had equal total weight. Each number below is an average over the six test people. Positive Brier gain means the ordered model predicted better. Guessing .5 gives a Brier error of .25 for these balanced windows.

| Test task | Unordered error | Ordered error | Gain (descriptive person-bootstrap 95% interval) |
|---|---:|---:|---:|
| Rivalry | .2637 | .2668 | −.00309 (−.00679 to +.00034) |
| Physical replay | .2644 | .2627 | +.00175 (−.00130 to +.00513) |

Neither model beat the constant probability in average Brier error. This timing feature failed to distinguish an approaching report reliably across people. The intervals resample held-out people with fitted predictions fixed. They omit training uncertainty, and six observations provide little precision. Report preparation, eye movements and unmeasured brain activity remain possible contributors.

Run `python reproducibility/phase96_prereport_timing.py /path/to/data` from the repository root. [Calculation](../reproducibility/phase96_prereport_timing.py) · [Numerical results](../results/phase96_prereport_timing.json)
