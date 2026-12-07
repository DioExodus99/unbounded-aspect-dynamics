# What detail survives after a display disappears?

Someone sees three colored bars. The bars disappear. A cue says to remember color, then a second cue asks about tilt instead. How well can that person recover the tilt of the **particular bar** being tested?

In our reanalysis of Liu and colleagues' third experiment, the reported tilt was closer to the correct bar than to either of the other two on **51.8%** of switch trials. When the final question asked for color, that figure was **78.6%**. With three exchangeable locations, a response unrelated to the target location assigns it one third of the credit on average. Some information about the initially unrequested feature remained available after the display was gone. The experiment measured later recall. It did not ask how clearly the observer had originally seen the feature. [Phase 1351](after_display/PHASE_1351.md) · [Original experiment](https://doi.org/10.3389/fpsyg.2024.1433405)

The 100 phases comprise **98 participant-level analyses from four published experiments, one control using the same bar trials, and one assistant record-reading test**. The bar data include 42,656 trials. The word data include 13,500 target-present trials and 1,682 target-absent controls. The assistant viewed 48 new cards. [Individual phase reports](after_display/) · [Recorded protocol](../reproducibility/after_display/PROTOCOL.md) · [All DNE pairs](../results/after_display/phases.tsv)

## Can the first cue make the other feature unavailable?

The bar experiments showed the memory display for 500 ms, followed by a 100 ms mask. The later cues indicated a feature to prioritize. The final probe specified the item's location. People used a color wheel or adjustable bar to report the remembered value. Two errors matter: naming the wrong value at the right location, and giving a value belonging to a different bar. The nearest-bar calculation addresses location, while the error calculation below retains the size of the mistake. [Experimental procedure](https://doi.org/10.3389/fpsyg.2024.1433405) · [Data and codebook](https://osf.io/vmsqa/)

| Comparison | Color error reduction, wheel steps | Tilt error reduction, degrees |
| --- | ---: | ---: |
| One neutral cue versus switching features, experiment 2, 31 people | +3.59 [0.71, 6.44] | +2.41 [1.37, 3.44] |
| One neutral cue versus switching features, experiment 3, 31 people | +4.51 [1.75, 7.15] | +1.46 [−0.48, 3.34] |
| Two neutral cues versus switching features, experiment 3, same 31 people | +3.44 [−0.99, 7.90] | +0.95 [−0.71, 2.74] |

Positive entries indicate lower error on switch trials. Intervals are descriptive 95% participant bootstraps. The color wheel has 360 steps. Tilt repeats after 180 degrees. A uniform guess has expected absolute error of 90 color steps or 45 tilt degrees. Experiment 3 switch errors averaged 37.48 color steps and 31.68 tilt degrees. Its 1,488 switch trials per feature put the correct bar closest on 78.6% [74.8%, 82.2%] of color reports and 51.8% [46.8%, 56.8%] of tilt reports, sharing credit for ties. These comparisons support recoverability. The matched two-cue control leaves uncertainty about whether switching offered an additional precision benefit of its own. [Participant and condition counts](../results/after_display/bar_cells.tsv) · [Means and intervals](../results/after_display/group.tsv)

## Does a later clue recover the word or what it looked like?

Rimsky Robert and colleagues briefly displayed a masked French word. A spoken word began 248 ms after the visual target's onset and was either related or unrelated in meaning. In experiment 2, people named the visual word, reported where it appeared and rated visibility. In experiment 3, the visual question concerned uppercase versus lowercase, and the ratings asked about confidence. Both questions were scheduled for every trial. Here the later cue supplied **semantic information**. It played a different role from a bar cue specifying **which feature to recall**. [Primary study and response order](https://doi.org/10.1038/s44271-026-00478-9) · [Source trial files](https://osf.io/kd2wh/)

| Change from unrelated to related speech | Experiment 2, 18 people | Experiment 3, 18 people |
| --- | ---: | ---: |
| Exact word match | 14.0% to 35.7% (+21.7 points) | 26.3% to 45.1% (+18.8 points) |
| Word-score change when the source also credits cue-based guesses on unrelated trials | +3.0 points | +6.7 points |
| Physical detail | Position, 69.3% to 71.3% (+2.1 points) | Letter case, 67.7% to 67.9% (+0.2 points) |
| Word rating, 0–8 | Visibility +0.51 | Confidence +0.91 |
| Physical-detail rating, 0–8 | Position visibility +0.25 | Letter-case confidence +0.20 |

Differences are calculated before rounding. Each nominal target duration (12, 24, 36 or 48 ms) has equal weight within person and cue condition. Related speech increased the rate of an exactly matched word **alongside a wrong physical-detail answer** by 6.6 points for position and 6.5 points for case. In experiment 3, the confidence people expressed in the word rose by almost a whole scale point, while the letter-case accuracy change had an interval of −1.9 to +2.4 percentage points. A person can find a word more identifiable without gaining much evidence about how its letters looked. [Per-observer results and catch ratings](../results/after_display/word_by_observer.tsv) · [Duration-specific results](../results/after_display/word_by_duration.tsv)

![Related-minus-unrelated cue effects for exact word matches, word scores crediting cue-based guesses, and physical details](../results/after_display/word_cue_results.png)

Bars in the figure span descriptive 95% intervals from resampling whole observers within each experiment. A related clue can suggest the right word through guessing alone. The ordinary exact word match includes that advantage. The authors also supplied a score that counts cue-associated guesses as correct on unrelated trials to make guessing more comparable across conditions. We recomputed both descriptive contrasts. The second score does not isolate perception, and neither contrast reproduces the authors' hierarchical guessing model. Word and feature ratings were also above zero on some target-absent trials. A rating increase cannot establish what anyone experienced before the clue arrived. [Original scoring method](https://doi.org/10.1038/s44271-026-00478-9) · [Analysis](../reproducibility/after_display/analyze.py)

## What can a later reader recover from an assistant's first record?

The assistant transcribed the colors and tilts of three bars per card before the later questions were opened. A reader program then received either the complete record or a copy retaining only the initially prioritized feature. It had no access to the image. On the 24 questions that kept the same feature, both records yielded 24 correct answers. On the 24 that switched, the complete record yielded 24 correct answers. The sparse record had no entry to read on those 24. Its expected score across all cards if it guessed uniformly on those missing entries is 62.5%.

The DNE pair is **[1.00 ∣ 0.50]** for exact matches with abstentions scored as misses. The sparse score follows directly from the deletion rule. The result shows how the content of an explicit record limits a later answer. It gives no measurement of the assistant's internal memory, subjective clarity or biological attention. Human observers recalled continuously varying features after masking. The assistant inspected static sheets with four discrete values per feature. [Phase 1352](after_display/PHASE_1352.md) · [Frozen transcription](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/02b27558b919cf76b899ed3abc90df56cc8eae79) · [Questions and decoded answers](../results/after_display/delayed_reader.tsv) · [Sheet 1](../results/after_display/sheet_1.png) · [Sheet 2](../results/after_display/sheet_2.png) · [Sheet 3](../results/after_display/sheet_3.png)

## What the source-file audit uncovered

For bar experiment 3, the raw responses reproduced all 372 published participant-by-condition averages to within 0.000001 after matching complete numerical profiles. Nine of the 31 profiles carried different numeric identifiers across the two files. A match here concerns a vector of published numbers. We did not infer personal identities.

For bar experiment 2, the full-trial calculation gives different absolute errors from the authors' summary. We tested a numerical explanation after observing that discrepancy. Sorting each cell's errors and averaging a lower portion reproduced all 248 published cells under a unique one-to-one match of eight-value profiles. Two profiles exchanged numeric labels. The largest compatible portions across cells contain 23,114 of 24,800 observations in total. This reconstruction shows which averages are compatible with the published numbers. It leaves open the original exclusion rule or reason. The primary analysis uses all 24,800 supplied trials. The authors' summary gives changes of +2.97 color steps and +2.83 tilt degrees against one neutral cue, in the same direction as the full-trial estimates. [Audited profiles](../results/after_display/summary_audit.tsv) · [Source-file averages and raw comparisons](../results/after_display/group.tsv)

The two human studies answer complementary parts of Joe's flash question. A person can still report an initially unrequested detail after the display disappears, and a later clue can help them name an object while leaving a particular visual detail uncertain. The remaining distinction is *when* that detail entered experience. A single experiment that withholds the feature question until after offset, varies the delay, and measures identification and clarity for that same feature would put both observations on the same trials. [Methods, controls and reproduction commands](../reproducibility/after_display/README.md)
