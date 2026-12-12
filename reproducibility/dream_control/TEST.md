# Proposed test · Can a person change one part of an image and leave the rest alone?

[Back to the evidence](../../results/dream_control/README.md)

A person might start an image, recognize it, try to change something, lose the setting or see the whole picture change. A yes/no question about success mixes these outcomes. This is a proposal for a supervised sleep study. No participant has been enrolled and the illustrative counts are invented.

## One useful comparison

Use two distinct objects on a neutral surface. For example, imagine a yellow cup beside a yellow book. Establish that a participant can picture and distinguish the objects while awake. Let an independent random assignment specify the object and new color. On an active trial, the instruction might ask the person to make the cup blue and keep the book yellow. In a passive trial, play the same object and color words with a previously learned signal to observe what appears. Counterbalance the signal meanings across people. Include trials with no object or color prompt to estimate spontaneous changes. Balance object, side, color, order and cue timing.

Run the same comparison in quiet wakefulness and at sleep onset, with sleep staging independent of answers. A lab should predefine timings, allowable probe burden, consent, scoring and stopping rules. Do not treat elapsed time as a sleep stage. Mark intervening arousals and analyze whether the cue itself woke the person. Keep lucid REM as a separate follow-up. Do not infer a progression through these states by comparing unrelated participants.

## Ask before giving away the target

Obtain a brief free description first. Distinguish an absent experience, an impression without details, remembered content and an unavailable answer. Ask the following in a fixed order. Preserve uncertainty.

1. **What** was happening immediately before the signal?
2. **Did** you realize at the time that you were imagining or dreaming?
3. **Which** objects, colors and background could you distinguish?
4. **Can** you recall any instruction, including what was supposed to stay the same?
5. **Were** you trying to make a change or did something happen on its own?
6. **How** did the other object and the background change, if at all?
7. **When** did you first notice the change relative to trying? Allow “I can't tell.”
8. **Would** you describe the scene as still present, replaced, or lost?

Code the account before revealing the assigned target. Have raters blind to condition code the two objects separately, then join to the assignment. A correct recollection of the cue alone does not earn a successful edit. A report of “all blue” with no objects distinguishable is a replaced scene. Reserve “both changed” for two identifiable objects. Ask confidence separately. Keep an independent record of the delivered cue, timing, physiological stage and any prearranged signal. A signal can provide a time marker without revealing all the visual content.

## Scoring and alternatives

The planned primary contrast is the within-person difference in selectivity between active and passive trials at each stage, then the sleep-onset contrast minus the waking contrast. Include every assigned opportunity at the specified stage in the denominator. Code +1 for target alone, −1 for other object alone, and 0 for both, neither or loss of the scene. Keep missing or unclassifiable observations separate. Bound their contribution between −1 and +1 per case. Record reports of no imagery, the rate of scene loss and each individual category alongside the score. Use equal person weights and uncertainty at the participant level, accounting for repeated probes. Report people missing a stage and sensitivity to that loss. Establish power from pilot-level participant variability before a confirmatory study.

Separate the opportunity to respond, cue recall, reported attempt and success conditional on an attempt. Comparisons restricted to successful cue recall or attempts are descriptive. Cue recall and attempts can themselves be altered by sleep. A broad color change may coexist with an intention. It cannot show selective control by itself.

| Constructed example | Only target | Only other | Both | Neither | Scene lost | Unknown | Known target hits per 20 | Selectivity range |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Mostly selective | 11 | 1 | 1 | 4 | 2 | 1 | 12 | 0.45 to 0.55 |
| Mostly global | 1 | 1 | 11 | 4 | 2 | 1 | 12 | −0.05 to 0.05 |
| Incomplete | 4 | 0 | 8 | 0 | 4 | 4 | 12 | 0 to 0.40 |

All three examples have 20 reported attempts, unlike the primary comparison which retains nonattempts too. The 60% target hit figure hides the difference. [Recompute the examples](scope.py) · [Outputs](../../results/dream_control/scope.tsv)

## Branch decisions

- If people describe vivid scenes but lose the active advantage over passive cues, examine goal recall, attempts and global changes before attributing this to control.
- If cue recall remains intact and reported attempts persist while only the target-specific advantage declines, a selective control change becomes more plausible. Check for task difficulty, arousal and suggestion.
- If the effect disappears when cue-induced awakenings are removed, test the awakening explanation first.
- If the uncertainty range includes both preservation and substantial decline, collect better matched observations. A nonsignificant change cannot establish preservation.
- If nobody can sustain a stable two-object image at baseline, this task cannot answer the question for that group.

**Stop at the measured claim.** Even clear selective influence would concern reported imagery. Establishing whether a biological mechanism is necessary for any experience requires a different line of evidence.
