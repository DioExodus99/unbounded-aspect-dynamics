# Phase 147 — What changes a perspective, and what makes one possible?

Joe Lewis asked what changes the contents of a person’s perspective from one moment to the next, and what allows a person to have any perspective at all. His example was seeing a red apple before learning the word or concept of color. These questions call for different comparisons.

Use the project’s [direct dual numerical reading](PHASE_52_DUAL_NUMERICAL_EQUIVALENCY.md). The first entry is the change in decision accuracy associated with clearer reports at matched word-display settings. The second is the percentage of people with covert command following among those without a bedside response. The pair describes different tasks, cohorts and quantities. Its entries are never added or averaged.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| First reading: clarity-associated accuracy difference (percentage points) | 15.37 | — | — |
| Second reading: covert command following among bedside nonresponders (percent) | 24.9 | — | — |
| Positive fraction if capacity is limited and detection perfect | 0.249 | — | — |
| Positive fraction if capacity is universal and detection limited | 0.249 | — | — |

## What changes the contents?

Sensory input, timing and the recent sequence of events shape what people can report seeing, remembering and feeling. In the [color experiment](PHASE_98_HUE_MATCH.md), 27 people matched a single remembered hue with an average error of 21.6° around the color wheel. Random guessing averages 90°. Adding five competing items [increased error by 45.8°](PHASE_99_COLOR_LOAD.md). Nobody had to say “red” to select the hue. All participants brought a lifetime of visual and language experience. This leaves open what red would look like before someone had formed a color concept.

In [353 observers](PHASE_114_OWNERSHIP.md), aligning the timing of seen and felt touch increased reported ownership of an artificial hand by 1.67 points on a −3 to +3 scale. The [hand-position estimate](PHASE_117_OWNERSHIP_DRIFT.md) tracked the ownership change weakly across people. In a [single awake clinical participant](PHASE_146_CAUSAL_COLOR.md), stimulation at two color-preferring sites changed the color they described on eight of eight trials. Together these results identify ways to change *which* experience a person reports, including a causal intervention with the viewed object held fixed.

## What makes a perspective possible?

Human lesion and intervention findings support a working account in which brainstem arousal pathways and thalamic–cortical activity help sustain the conditions for experience. [Focal brainstem injury](PHASE_140_BRAINSTEM_LESION.md) can impair arousal. [Central thalamic stimulation](PHASE_141_THALAMUS_CROSSOVER.md) changed responsiveness within one already minimally conscious person. Those results constrain where and how to look. They leave open which ongoing activity is sufficient for there to be something it feels like to be that person.

Immediate communication, remembered detail and experience can come apart. There were [178 affirmative reports after deep sleep](PHASE_125_DEEP_SLEEP.md). In the clinical command study, [60 of 241](PHASE_142_COVERT_COMMAND.md) people without visible command following showed it on EEG or fMRI. Conversely, [69 of 112](PHASE_143_COMMAND_NEGATIVE.md) who followed commands visibly had a negative brain-based task result. These are observations about the expression of capacity. A negative result does not settle whether someone had an experience.

## Why the two questions remain distinguishable

The numerical pair above is **[15.37 percentage points ∣ 24.90 percent]**. The first entry relates a change in reported clarity to a decision. The second counts an independent route for detecting command following. For an explicit thought experiment assume zero false positives and let the detected fraction equal the fraction with the relevant capacity times the chance that the test detects it. Perfect detection in 24.9% capable and 24.9% detection in 100% capable both reproduce 60/241. Neither scenario estimates actual prevalence. Without another constraint, this observation alone cannot select between them. Failure to follow commands can also occur in someone having an experience who cannot understand or sustain the task.

The EEG calculation reached a similar practical limit. Across [554 source recordings](PHASE_129_SLEEP_LABEL_AUDIT.md), adding posterior slow and alpha power to sleep stage and eye activity produced [no consistent improvement across laboratories](PHASE_136_EEG_LAB_TRANSFER.md). One archive’s 11 missing reports had also been recorded as negative in the combined registry. Treating them as unknown changed the evidential denominator. These analyses do not identify a universal electrical signature, a discrete material core, or the mechanism that makes redness feel as it does.

## A test that could narrow the gap

In the same participants across wake and sleep onset, interleave faint color targets, blank catch trials and probes about internally generated experiences. Keep luminance controlled. Obtain a nonverbal hue match, an immediate visibility rating when possible and a later report that distinguishes no content, forgotten content and inability to respond. On separate, randomly selected trials ask a simple voluntary command with independently randomized response mapping. Score subsequent memory separately. This crosses evidence about *which content* occurred with an independent opportunity to demonstrate *access*.

A content-specific signal should predict reported hue above stimulus and eye controls on held-out people. A candidate capacity signal should generalize across colors and to internally generated reports when sensory input or response mode changes. A signal that only tracks movement, recall, or the physical color fails its intended test. Even a successful crossed prediction would identify a candidate neural correlate. A stronger causal conclusion requires a separate intervention and independent replication.

These are 50 exploratory phases using overlapping sources, including ten published-aggregate checks and a final mathematical synthesis. They are not 50 independent experiments. None provides direct access to another person’s private experience.

[All 50 reports](../PHASE_INDEX.md) · [Source downloads and whole-series verification](../reproducibility/PERSPECTIVE_SERIES.md)

Run `python reproducibility/phase147_perspective.py /path/to/data`. [Calculation](../reproducibility/phase147_perspective.py) · [Full numerical result](../results/phase147_perspective.json)
