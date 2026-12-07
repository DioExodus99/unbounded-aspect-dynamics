# Phase 97 — Reported color, timing and the experience of redness

Joe Lewis proposed a red apple as the target of this investigation. A camera can classify the apple’s color. A person can describe the redness they experience. Correct classification alone does not tell us whether a system has a point of view. *Phenomenal consciousness* means there is something it is like to undergo an experience. The qualities of that experience, such as how red looks or pain feels, are often called *qualia*. “Inner movie” is a metaphor for that point of view; the term also covers nonvisual experience such as taste or pain. The scientific question is which physical processes account for these qualities. [Nagel, 1974](https://cogsci.ucsd.edu/~rik/courses/cogs1_w10/readings/nagel74.pdf) · [Stanford Encyclopedia of Philosophy, Qualia](https://plato.stanford.edu/entries/qualia/)

## A second test on the same EEG windows

Can the order of changes in two brain rhythms predict **which color** someone reported? We applied the Phase 96 models to the earlier window of each stable, previously reported red or green interval. In rivalry each eye received a different stimulus and the participant indicated which color dominated. In replay the computer changed the physical display. Red and green were given equal total weight within each person when fitting and scoring. A subject’s data never entered training for their own predictions. The color label comes from their most recent report. The next report lies at least 1.3 s after this window ends. A change in their unreported experience during the window is possible. [EEG methods](PHASE_96_PREREPORT_TIMING.md) · [Rivalry and replay experiment](https://doi.org/10.1111/ejn.15554)

| Held-out task | Windows for color | Unordered color error | Ordered color error | Brier gain for color |
|---|---:|---:|---:|---:|
| Rivalry | 222 | .26866 | .26791 | +.00075 (person-bootstrap 95% interval −.01299 to +.01354) |
| Replay | 218 | .29923 | .30964 | −.01041 (−.02238 to +.00038) |

Using the project’s [direct dual numerical reading](PHASE_52_DUAL_NUMERICAL_EQUIVALENCY.md), the pair is **[gain for approaching report ∣ gain for reported color]**. For rivalry the measured pair was **[−.00309 ∣ +.00075]**. For replay it was **[+.00175 ∣ −.01041]**. Positive values indicate improved probability estimates. All four intervals include zero. Neither model improved on the .25 constant-guess Brier error for these balanced outcomes. This small test offers no reliable cross-person marker of the reported color. It also cannot establish what redness feels like to the participant. A failed two-band temporal readout leaves other spatial patterns, frequencies and timescales open.

## What fifteen phases establish

| Level | Observation | Scope |
|---|---|---|
| Ions and excitability, 83–85 | A K⁺ gradient sets an equilibrium voltage. In a membrane model, equal injected charge produced different spike counts depending on timing and recovery. | Physical calculation and squid-axon simulation. Neither measured a human experience. |
| Stable input and changing perception, 86–89 | People reported both interpretations in 333/516 usable cube trials and 127/275 face–vase trials. Position and response mapping influenced or tracked the reported outcome. | Reports, fixation, and task demands matter. The data do not date an internal switch exactly. |
| Personal history, 90 | Past sessions predicted a person’s later face–vase preference in 18/24 cases versus 14/24 for the group rule. Both rules got 17/24 for the cube. | Stable preferences vary with the task. |
| Cortical sites and communication, 91–94 | Ninety-eight contacts responded in the same direction across images. Stable-percept analyses showed a relative excess of certain directed connections, especially occipital-to-temporal for the cube’s less preferred percept. | Clinical coverage was uneven. Directional statistics measure prediction. They cannot establish causal signal transmission. |
| Physical replay and temporal EEG, 95–97 | The average participant’s median display-to-report delay was about .45 s. Adding early/late theta and alpha order gave no consistent prediction benefit in new people. | Behavioral and EEG sample sizes differed. The EEG pilot used six complete recordings. Neither outcome directly measures phenomenal experience. |

The fifteen phases cover mechanisms from ions to human perception. They reuse two human experiments and a membrane model. They leave major parts of brain function open, including how pain and taste arise, how arousal enables experience across states, and how bodily signals contribute. A local circuit maintaining a particular percept and a broader system enabling consciousness remain compatible.

## A test closer to the red apple

Show a briefly masked red or green target and vary its visibility. On each trial, obtain a forced color choice. On a randomly chosen subset, also ask whether there was a color experience, how it looked, and how certain the observer is. Delay and randomize the response mapping until after the neural window. Include blank trials to estimate false reports of seeing a color. Compare physically identical targets with comparable discrimination performance and differing visibility ratings. Check how confidence, attention and eye movements affect the comparison, and whether enough such trials exist within each person.

Before evaluating new participants, fix separate predictions for color choice, reported visibility and color appearance. A feature that predicts choice alone supports discrimination. A feature that also tracks reported appearance under the controls would be a candidate correlate of experience. Report bias could still contribute. Establishing necessity would take separate causal evidence, and the subjective quality itself remains known first-hand to the person.

## Reproduction and data access

Use Python 3.11 or later, NumPy, SciPy, pandas, h5py and scikit-learn. Phases 83–85 take no arguments. For Phases 86–97 pass a directory containing the relevant files. The scripts verify source checksums, and results are aggregate numbers. Each report’s last line links the exact calculation. [Fifteen reports in the phase index](../PHASE_INDEX.md)

| Phases | Public input |
|---|---|
| 86–89 | OnlineBehavioralData.mat from [Hardstone et al.’s trial-level archive](https://doi.org/10.6084/m9.figshare.16716106) |
| 90–94 | Data.mat from the [authors’ pinned figure-data directory](https://github.com/BiyuHeLab/NatCommun_Hardstone2021/tree/fec2ee0a08a26559fc4a33d1c0d1527ff866b03e/ExperimentalFigures) |
| 95 | Behavioral.zip from [Drew et al.’s raw data](https://osf.io/aksh3/) |
| 96–97 | EEG.zip and 05_INFO_FILES_preproc.zip from the [same source](https://osf.io/aksh3/) |

The public EEG archive matches its published checksum but lacks a central directory. The script can operate directly on that file, reading only complete, CRC-verified signal/header/marker sets outside the discarded folder. The final incomplete recording is skipped. All neural findings here concern signals from groups of neurons. No phase observed individual ions moving through a human during a conscious experience.

Run `python reproducibility/phase97_content_and_timing.py /path/to/data` from the repository root. [Calculation](../reproducibility/phase97_content_and_timing.py) · [Numerical results](../results/phase97_content_and_timing.json)
