# Phase 51 — What carries forward when a prepared action has to change?

Joe Lewis proposed that experience prepares a person to act and that the person can improvise when the plan no longer works. This phase separates the **goal**, the **initially cued action**, and the **action actually taken**. It examines a prescribed alternative using original behavioral records and a chosen alternative using published navigation findings.

## An instructed switch

We reanalyzed the behavioral files from Experiment 1 of Hervault and Wessel (2025). Participants normally pressed the foot pedal indicated by an arrow. On some trials the arrow reversed after a variable delay. The goal of following the current arrow stayed fixed, while the required movement changed. Participants knew the alternative in advance. The original experiment included TMS; this analysis uses only recorded behavior and makes no estimate of stimulation effects. [Original study](https://doi.org/10.1523/JNEUROSCI.1537-24.2025) · [OSF data and task](https://osf.io/8kmuv/)

We committed the [analysis plan](https://github.com/DioExodus99/unbounded-aspect-dynamics/blob/7dbafb063eadecae4055ecf2a521038283a0aa50/notes/PHASE_51_ACTION_REVISION_PLAN.md) before computing the results. All 24 participants contributed six experimental change blocks each. On each change trial we cross-checked the initial direction, recorded pedal code and task outcome. They agreed on all 4,320 trials. A both-pedals code records that both were pressed during the response window. It does not specify their order or whether they were pressed simultaneously.

| Recorded response on a change trial | Trials | Share |
|---|---:|---:|
| Only the newly instructed pedal | 2,133 | 49.38% |
| Both pedals | 1,701 | 39.38% |
| Only the originally instructed pedal | 427 | 9.88% |
| Neither pedal | 59 | 1.37% |

The descriptive 95% participant-bootstrap interval for the replacement-only fraction was 47.96–50.67%. The staircase moved the signal later after success and earlier after failure. Consequently the overall success rate describes this adaptive task. The breakdown of unsuccessful responses reveals something the 49% figure hides: both pedals were recorded almost four times as often as the old pedal alone. The files cannot establish whether a double press reflects a deliberate correction.

The participant-average median time for successful switches was **509 ms** from the change cue (descriptive 95% interval 487–534 ms). The task derives this field from initial-cue reaction time minus scheduled signal delay. The timing analysis retained 2,102 replacement-only trials in the planned 150–1,000 ms window. Of 31 outside the window, eight registered a replacement on or before the nominal change time. These remain in task-coded accuracy; restricting success to time-valid replacements gives 48.66% of all change trials.

The corresponding ordinary GO latency in the same blocks was **521 ms** from the initial cue (498–544 ms; 8,067 eligible correct responses). The clocks start at different cues, and change latencies select for successful replacements. Their difference cannot establish a switching advantage. Accuracy includes all trials and blocks, including omissions; the authors' published filtering and mean-latency estimand differ.

## Choosing a detour to the same destination

Fakhari, Khodadadi and Busemeyer (2018) provide a closer test of choosing an alternative. In Experiment 2 their participants learned routes with different reward costs. The previously optimal route was blocked on 13 of 40 test trials. The authors classified 27 of 36 participants as choosing the best remaining route, seven as choosing the other detour, and two as failing to replan. Thus participants could preserve the destination while choosing different routes. These are the authors' participant-level classifications, not trial-level arrival rates. We reviewed the published analysis and did not independently analyze maze trajectories. [Study](https://doi.org/10.1016/j.cogpsych.2017.12.002) · [Author-hosted article, Experiment 2](https://jbusemey.pages.iu.edu/FakhariCogPsy2018.pdf)

## What follows for the core hypothesis?

The evidence shows how to measure a change of action while an externally assigned goal persists. In the pedal task the alternative was specified; the maze allowed a choice among alternatives. Neither recorded whether a goal felt continuous to the person, or whether the person consciously invented a new plan. Learned policies and ordinary response competition remain sufficient alternatives for these observations.

A next experiment could fix the destination, independently vary how much route knowledge people acquire before a blockage, and leave the detour unspecified. Record the first alternative chosen, time from encountering the barrier to committing to it, and whether the original destination is reached. Compare with trials where the destination actually changes. That contrast would distinguish preserving a goal from general skill at following the latest cue.

## Reproduce

The [Python script](../reproducibility/phase51_action_revision.py) reads only the behavioral matrices inside the original archive and verifies its SHA-256. The [machine-readable result](../results/phase51_action_revision.json) gives counts and equal-participant averages with descriptive intervals from 10,000 bootstrap draws (seed 51). No participant data were uploaded to this repository and the earlier EEG holdout was untouched.

```bash
curl -fLsS https://osf.io/download/4an3y/ -o SCM1_Task.zip
python reproducibility/phase51_action_revision.py SCM1_Task.zip
```

Requires Python 3.11 or later, NumPy and SciPy. The source files are the task code SCM1_run_change_block.m and the DataChange matrix in each of the 24 behavioral MAT files. Outcome and latency fields were also checked against the authors' [behavioral analysis script](https://osf.io/wb8up/).
