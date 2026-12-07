# Phase 95 — How far does a report lag a physical visual change?

How far can the timestamp of a button report lag the stimulus it describes? In an independent binocular rivalry study, Drew and colleagues also replayed physical changes on the screen. We analyzed actual display-flip timestamps and key events in the released behavioral files. We used the 30 main-directory records left by the authors’ behavioral file rule (excluding participant 12), without double-counting copies in the discarded-EEG folder. [Study](https://doi.org/10.1111/ejn.15554) · [Behavioral.zip and marker documentation](https://osf.io/v5frc/)

We selected pure red or green display states immediately following a code-4 transition, with a subsequent flip available to end the scoring window. Of 3,236 opportunities, 2,471 had a matching first new pure-color report before the next display change, 76 had the other color first, and 689 had no new pure report. For 28 people with at least one matching event, the mean of individual median lags was 448 ms (participant-bootstrap 95% interval 384–530); the median of those medians was 416 ms.

This is a conditional stimulus-to-report delay. It combines display processing, perception, deciding and movement. It omits ongoing key holds and responses arriving after the next flip. During rivalry the true onset of an internal perceptual change is unknown. Subtracting one universal delay from every press would introduce unwarranted precision.

Run `python reproducibility/phase95_replay_latency.py /path/to/data` from the repository root. [Calculation](../reproducibility/phase95_replay_latency.py) · [Numerical results](../results/phase95_replay_latency.json)
