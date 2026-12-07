# Which detail can be recovered after the display disappears?

This exploratory secondary analysis continues Joe Lewis's distinction between noticing a flash and reading it. The publications' directions of effect are known. Source schemas, published sample sizes and example cells were inspected before recording this protocol. Each human phase indexes a participant-level analysis from an existing experiment. The controls in the last two phases answer different questions.

| Phases | Evidence and comparison |
| --- | --- |
| 1253–1283 | In Liu and colleagues' bar Experiment 2, compute each of 31 participants' changes in color and orientation error when a first cue indicates the other feature and the second redirects attention, compared with a single neutral cue. |
| 1284–1314 | Repeat using all 31 participants in bar Experiment 3. Also compare switching with a single late instruction and, where available, two neutral cues. Use all supplied raw trials. Verify against the authors' rounded participant summaries and disclose discrepancies. |
| 1315–1332 | For 18 participants in the masked-word Experiment 2 of Rimsky Robert and colleagues, compare a related versus unrelated spoken cue on word identity, position accuracy, and separate ratings of word and position visibility. |
| 1333–1350 | Repeat for 18 participants in their Experiment 3, which asks about letter case and collects confidence. Never pool visibility and confidence. |
| 1351 | In bar Experiment 3, hold the number of cues constant. Compare the switch condition with two neutral cues. Test which target was recovered using a within-trial comparison with the two other bars, giving fractional credit for ties. |
| 1352 | Read 48 new three-bar cards before seeing any of the subsequent questions. Freeze the assistant's six categorical entries per card. A program with access only to those entries answers one later question per card under two memory policies. One keeps both features at all locations, the other keeps only the initially prioritized feature. Half of the queries switch features. Missing entries elicit an abstention. Report exact matches, missing answers and expected performance if missing answers are guessed uniformly. |

## Measurements

Compute wrapped absolute error on the color circle (360 steps) and undirected orientation circle (180°). Calculate neutral minus switch error for each participant on each coordinate. Compare the authors' summary-file values as a second specification. Report color and orientation separately, using one color-wheel step or one orientation degree as the respective DNE unit. Report raw error and performance relative to uninformed uniform responding and the target-location control. Where a group interval is shown, resample whole participants within an experiment using a fixed seed and equal weight per participant. These descriptive 95% intervals do not adjust for multiple comparisons.

For words, first match the answer string to the target using zero normalized Levenshtein distance. As a sensitivity check also use the source's word_acc, which can credit cue-associated guesses on unrelated trials. This score is not the ordinary exact-match rate. The second DNE coordinate is actual position or case correctness. Use target-present trials and equal weights for the four nominal durations within each observer and condition. Document missingness. Compute a related-minus-unrelated contrast separately for the two ratings (0–8), with target-absent ratings as a reference. The semantic cue can suggest an answer. No direct comparison of texture perception between models and people is planned for this series.

Direct DNE pairs keep both results with their respective units. Encode the second entry as two raised to the numerical reading in the stated unit. Verify decoding each row and the group geometric mean. These operations preserve information supplied by the records.

The assistant makes an untimed transcription from three sheets of 16 cards in one conversation. It knows the design, color and slope labels. It will view each sheet once and record all entries before executing the question generator or scorer. The delayed reader receives a frozen transcript. The sparse policy is imposed in software. This tests what information a later reader can recover from a record. It does not reproduce human exposure timing, measure internal model memory or collect an assistant experience rating.

[Bar study](https://doi.org/10.3389/fpsyg.2024.1433405) · [Bar data](https://osf.io/vmsqa/) · [Word study](https://doi.org/10.1038/s44271-026-00478-9) · [Word data](https://osf.io/kd2wh/)
