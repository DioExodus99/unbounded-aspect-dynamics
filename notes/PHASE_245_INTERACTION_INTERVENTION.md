# Phase 245 — Which timing experiment could distinguish joint action from an ordinary local effect?

Which timing experiment could distinguish joint action from an ordinary local effect?

Proposed human experiment using sensory stimuli. Randomize auditory evidence present/absent and visual evidence present/absent, crossed with aligned/offset timing. Use matched-intensity controls, balance order, independently test sensory detectability, and verify comparable arousal and response capacity. Record onset-locked EEG and immediate syllable reports; randomize report mapping after stimulus offset. The primary behavioral endpoint is the aligned minus offset difference in the four-cell probability contrast, defined in advance.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Matched-time specific model, report contrast | 0.15 | — | — |
| Offset-time specific model, report contrast | 5.551e-17 | — | — |
| Predicted difference between contrasts | 0.15 | — | — |
| Additive control difference between contrasts | 0 | — | — |

A timing-selective sensory interaction predicts a larger contrast for aligned inputs. Compare an additive sensory model with a nonlinear report readout, and a joint-timing model on held-out listeners. A timing-sensitive difference persisting across response mappings would support a content mechanism.

The probabilities are illustrative design values. Changing sensory timing can change attention, cue reliability or nonlinear report selection. Even a causal effect on perception would leave the enabling mechanism for having any experience open.

[Gonzales et al., audiovisual perception](https://pmc.ncbi.nlm.nih.gov/articles/PMC8046930/) · [Response-scale counterexample](PHASE_244_RESPONSE_SCALE.md).

Run `python reproducibility/phase245_interaction_intervention.py /path/to/data`. [Calculation](../reproducibility/phase245_interaction_intervention.py) · [Full numerical result](../results/phase245_interaction_intervention.json)
