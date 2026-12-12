# Phase 55 — What carries across a gap in observation?

A researcher asked a participant in a lucid dream for the result of eight minus six. The participant signaled two with his eyes, did it again when asked a second time, and recalled the expression after waking. This ties a specific waking memory to an event recorded during sleep in the same individual. The eye signals let researchers compare what happened during the dream with what the participant remembered afterward. [Konkoly et al., Figure 2](https://doi.org/10.1016/j.cub.2021.01.026)

## Two questions about the same exchange

The first question is whether the in-sleep signal matched the correct numerical answer. The second is whether the waking account matched the expression actually presented. In Figure 3, the delivered subtraction and the subsequently reported addition happen to give the same number. The mismatch could have arisen during perception in the dream or during later recall. The recorded answer cannot locate it in time.

| Published example | Delivered in REM sleep | In-sleep answer | Expression recalled on waking | Numerical answer matches | Recalled expression matches |
|---|---|---:|---|---|---|
| Figure 2, USA | 8 − 6 | 2 | 8 − 6 | Yes | Yes |
| Figure 3, Germany | 4 − 0 | 4 | 4 + 0 | Yes | No |

For Joe Lewis's [dual numerical system](PHASE_52_DUAL_NUMERICAL_EQUIVALENCY.md), call those two agreement scores $a$ and $b$ and write $[a\mid 2^b]$. Figure 2 gives $[1\mid2]$, decoded as $(1,1)$. Figure 3 gives $[1\mid1]$, decoded as $(1,0)$. Both people remembered the answer; one remembered a different operation. These selected examples score agreement with a presented expression. They do not measure the fraction of dreams remembered accurately. The repeated expression in Figure 2 counts once here. [Primary study, Figures 2 and 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC8162929/)

## How often was there a readable answer during sleep?

Adding all nine task rows in the paper's Table 2 gives the following counts. These trials come from REM periods with a verified lucidity signal. Six participants contributed the 29 correct answers. Most attempts produced an ambiguous signal or none. A missed signal tells us little about what, if anything, the person was experiencing then. [Primary study, Table 2 and signal-scoring methods](https://doi.org/10.1016/j.cub.2021.01.026)

| Scored trials | Correct | Incorrect | Ambiguous | No response | Correct / all attempts | Correct / definite answers |
|---|---:|---:|---:|---:|---:|---:|
| All four sites | 29 | 5 | 28 | 96 | 29/158 = 18.4% | 29/34 = 85.3% |
| Excluding the single participant at the French site | 8 | 3 | 8 | 74 | 8/93 = 8.6% | 8/11 = 72.7% |

The French participant contributed 21 correct answers over 65 attempts using several tasks. The other sites used arithmetic. Removing the French site changes both the participant mix and the tasks. Correct answers still occurred at each of the three remaining sites. The percentages describe attempts clustered within individuals. Table 2 has no waking-recall column, so these data cannot estimate the probability of later remembering a correct exchange.

## What a correct waking answer can establish

Suppose a dreamer signals one of four equally likely, randomly selected cues correctly during sleep. On waking they identify the cue without a hint. Consider three possible histories, all in the same physical person:

| Hypothetical history after the in-sleep signal | Probability of a correct waking identification under the stated assumptions |
|---|---:|
| Experience continues and the cue is remembered perfectly | 1 |
| Experience pauses and resumes with the cue remembered perfectly | 1 |
| Experience resumes with no cue information, and the person guesses independently | 1/4 |

The [calculation](../reproducibility/phase55_dream_continuity.py) enumerates all 16 equally likely cue-and-guess combinations. The two memory-preserving histories produce identical joint distributions of cue, in-sleep answer and waking answer. The result also holds with imperfect memory if both histories have the same probability of each waking answer for each cue. The one-in-four value belongs to this balanced hypothetical task. The actual dream study used several tasks with different response possibilities.

Repeated identification above the guessing baseline, with no cue leakage, would be evidence that information crossed the interval. The two perfect-memory models show why even perfect identification cannot establish an unbroken stream of experience. Whether the *same subject* persists is a further question. It is coherent for the same individual to resume experiencing after a pause. Labeling the later viewpoint as the same or as a successor changes none of the predicted records unless an account specifies some independent consequence of that distinction.

## A sharper test

Give the sleeper one of four balanced cues chosen only after their lucidity signal. Use a prelearned one-to-one mapping so the in-sleep response uniquely identifies the cue. For arithmetic, choose prompts with distinct answers across all admissible prompts. On waking, collect a free account first, then a forced choice with no feedback or replay. Obtain the waking report after unsuccessful in-sleep attempts as well. Use independent scoring, retain ambiguous signals, compare with sham periods, and report performance per participant. Conditioning on in-sleep success can change the cue mix, so estimate the guessing baseline for those trials separately or balance them by cue. This tests content transfer. Any proposed physical core would also need a measurement that makes a different prediction when the reported content and its memory are held fixed.

[Analysis plan](https://github.com/DioExodus99/unbounded-aspect-dynamics/blob/6690278dfd6386c24ad0910ac7e29a7c8256237b/notes/PHASE_55_CONTINUITY_PLAN.md) · [Reproducer](../reproducibility/phase55_dream_continuity.py) · [Machine-readable observations and hypothetical distributions](../results/phase55_dream_continuity.json)

Run with Python 3.10 or later:

```bash
python3 reproducibility/phase55_dream_continuity.py
```

This analysis uses published task counts, examples and sleep scoring. No raw sleep recordings were rescored here.

[Follow-up on dream awareness, control and missing reports](../results/dream_control/README.md) · Phases 305,205–405,204.
