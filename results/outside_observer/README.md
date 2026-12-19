# What can an outside observer infer about a point of view?

**19 December 2026** · UAD phases 2,609,739,519–2,609,739,619 · Exploratory research

[Read all 101 questions](../../phases/outside_observer/README.md) · [52-page reading edition](Questions.pdf) · [Methods and replay](../../reproducibility/outside_observer/README.md) · [Machine-readable records](records.json)

**Partly.** An observer can establish what a system needs to perform a particular task once the allowed information routes are specified. The evidence here leaves open which physical conditions, if any, are necessary or sufficient for subjective experience.

Suppose you see three marks, each to your left or right. Only after they disappear do you learn which one you must recall. There are eight possible patterns. If two patterns leave exactly the same memory, choose a position where they differ. You will have to give the same answer to two questions that need different answers. **Eight distinguishable memory states are necessary and sufficient** for every answer to be right if memory is the only route across the delay.

Exhaustive enumeration gives a best score of 23/24 with seven states and 24/24 with eight. Give the system a readable external copy and one internal delay state suffices. Ask the question before the marks appear and two states suffice. A perfect score alone cannot locate the memory or tell us whether remembering felt like anything. [Main answer](../../phases/outside_observer/2609739519.md) · [Proof and assumptions](../../reproducibility/outside_observer/central/README.md)

## A calculation for what remains hidden

Keep **every physical history consistent with the readings and stated constraints**. For a property of interest, calculate the values it takes across those histories. If all agree, that property is recoverable under the model. If they disagree, retain the alternatives. Look for a measurement whose predictions differ between those alternatives by more than its uncertainty.

This is a use of established ideas in [observability and identifiability](https://pubmed.ncbi.nlm.nih.gov/31266417/). It extends the project's [spherical calculation](../../notes/PHASE_1353_SPHERICAL_DNE.md) by asking what information each representation preserves. A different coordinate system alone cannot separate histories that produce exactly the same readings.

### An example with the sodium–potassium pump

Let p be the forward cycle rate, u the sodium leak inward and v the potassium leak outward. The two net rates are 3p − u outward and 2p − v inward. The constructed examples below use femtomoles per second and assume one ATP per cycle with 50 kJ/mol of available chemical energy.

| Cycles p | Sodium leak u | Potassium leak v | Net sodium out | Net potassium in | Chemical power |
|---:|---:|---:|---:|---:|---:|
| 8 | 15 | 12 | 9 | 4 | 400 pW |
| 13 | 30 | 22 | 9 | 4 | 650 pW |

Increasing the three rates together by (1, 3, 2) leaves both readings unchanged. Thus **9 and 4 imply at least 3 fmol/s of cycles** when leaks are nonnegative. A finite upper bound needs another constraint. Measuring net ionic current from the same two ions repeats information we already have. A calibrated measurement of sodium leakage gives p = (9 + u)/3. A reading of 15 ± 0.3 then narrows p to 7.9–8.1 if the net rate is exact.

[Pump calculations](../../reproducibility/outside_observer/pump/README.md) · [Explore the model offline](Pump.html) · [Previous energy analysis](../../notes/ION_ROUTES_7056_10055.md)

## How the other tests change the answer

| Evidence | Finding | What remains open |
|---|---|---|
| [Two archived rotary sodium motor simulations](../../phases/outside_observer/2609739540-2609739559.md#phase-2609739554) | At 1,000 retained times, 106 carefully placed extra totals suffice to recover every yes/no protein contact flag. Recovering every water and protein count pair requires 131. | At 106, 26 count pairs remain unresolved. We used the full fraction history, a cap of 12 and a change bound of 3 per ns estimated from the opposite run. This is a retrospective minimum for fixed schedules under those assumptions. |
| [Sensory models](../../phases/outside_observer/2609739560-2609739579.md) | A reported location shift can come from a change in perception, a reporting change or both. A second reading helps if its relation to those causes is known. | An uncalibrated second channel can reproduce the same ambiguity. |
| [Earlier human grating results](../../phases/outside_observer/2609739580-2609739599.md#phase-2609739588) | Among 7,443 eligible target-present trials in 19 complete observers, 1,994 of 5,544 correct choices were followed by an “unseen” report. A “seen” report followed 134 of 1,899 incorrect choices. | These are pooled counts from existing summaries. A correct choice can be a guess. A report can be mistaken. Neither reveals the experience with certainty. |
| [Final question](../../phases/outside_observer/2609739600-2609739619.md#phase-2609739619) | Two rules attach experience to stored or accessible information. They agree on every observable outcome in the toy device while disagreeing on experience in two of eight settings. | The example makes the proposed experience flag causally silent. A theory predicting a distinct observation could be tested. |

The [rotary motor](https://doi.org/10.1038/s42003-026-11442-y) and the sodium–potassium energy model are different systems. The [word study](https://doi.org/10.1371/journal.pone.0292438) and [grating study](https://doi.org/10.1038/s41598-025-92490-y) contribute existing human summaries. These records supply no joint pump and experience measurement. See the [human analysis](../../reproducibility/outside_observer/people/README.md), [physical inputs](../../reproducibility/outside_observer/inputs/README.md) and [discussion of reporting in consciousness research](https://pubmed.ncbi.nlm.nih.gov/26585549/).

## Did the spherical calculation help?

The [plan and model pairs](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/a7fbb977c6fbbb3100b9b937b49a524697da29fe) were public before the following synthetic comparison was scored. The substantive questions, examples and archive reanalyses preceded that plan.

Each question has four checks, plus a separate two-account comparison on 100,000 indexed cases. Six conditions reuse each case. That yields **10,100,000 synthetic cases** and **60,600,000 paired decisions**. These counts describe deterministic calculations sharing models, readings and error patterns. There are no new study participants.

The plane and spherical rules made the **same decision every time**, including abstentions. This follows from placing both predicted centers equally far from the origin. The [algebra](../../reproducibility/outside_observer/PLAN.md) shows that the two score differences always have the same sign. All 12,408,327 near-zero angular score differences were exact ties. The result applies to this centered comparison. It gives no general ranking of coordinate systems.

| Two readings compared with the first alone | More correct | Same number correct | Fewer correct |
|---|---:|---:|---:|
| Ordinary errors | 95 | 5 | 1 |
| Identical errors across channels | 95 | 6 | 0 |
| Selective loss of the second reading | 95 | 5 | 1 |

**Why 95 is a limited result.** In 87 of 101 pairs the first reading was deliberately identical for both accounts. Adding a distinguishing signal has an advantage by design. Four pairs (questions 1, 44, 98 and 100) coincide even on both clean readings. Under the null control, correct and wrong counts were equal at 4,835,546 each. All cases count in the denominator, including abstentions.

The one ordinary loss was question 69. When distinguishing a synthetic version of the grating summary from an idealized perfect correspondence, the first reading alone got all 100,000 model labels right. Adding the second reduced that to 99,942. **The 58 errors are simulated classifications of model labels.** The human counts above are unchanged.

An independent counting algorithm matched all 606 combinations of question and condition. This checks the arithmetic. The selected models, error scales and observations still need external validation.

[Summary](summary.json) · [Scores](scores.csv) · [Paired gains and losses](paired.csv) · [Severity levels](severity.csv) · [Examples](examples.csv) · [Case ledger](cases.csv) · [Read one case](../../reproducibility/outside_observer/case.py)

## The next distinguishing test

Keep the late cue and vary whether the system can read an external copy after the delay. Check that the copy really is inaccessible in the blocked condition and that earlier cues, feedback and other storage routes cannot carry the pattern. The model predicts that a device with only seven distinguishable internal states must miss at least one of the 24 possible queries when blocked. If it answers all of them reliably, audit the state count and information routes. This tests the memory claim. A test of subjective experience would also need independently motivated rival accounts that predict different observations.

## Reading and reuse

The [phase directory](../../phases/outside_observer/README.md) links each numbered answer. Expand its diagnostic section for the rival predictions, assumptions, failure tests and an observation that could change the conclusion. The [PDF](Questions.pdf) collects the answers, checks and limits. Download [Reader.html](Reader.html) and open it locally to search the collection. The [replay guide](../../reproducibility/outside_observer/README.md) explains how to check both the questions and the synthetic grid.

The new public series contains 101 phases and 404 checks. The identifiers between the earlier public series and this one are [reserved](../../PROVENANCE_AND_GAPS.md#outside-observer-numbering). The numbering does not count independent discoveries.
