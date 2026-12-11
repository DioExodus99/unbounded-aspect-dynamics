# Which record guides a prediction, and which guides recollection?

**UAD phases 85,205–90,204.** Suppose a prediction and an account of an earlier event both fit the facts. An experimenter can still be wrong about where those answers came from. We constructed two programs with identical answers before an edit. After the same edit, one changed its account in every matched case and the other kept its account in every case. The test works because we know exactly which record was edited in these programs. [Previous UAD study](../source_origins/README.md) · [Ordered phase directory](../../../phases/README.md)

## The intervention that separated two programs

Imagine a machine that sees a flash and uses its working log to send a parcel left or right. One version stores a note at the time of the flash and reads it later when asked what happened. The other saves only the working log and produces the later report from whatever the log currently says. Give both programs the same initial log error and the same possible transcription error. Before an edit they agree on both outputs for every possible input. Even complete records of those ordinary answers cannot distinguish these two implementations.

Now flip just the working log after the note would have been saved. The rule that routes the parcel stays fixed. A sham rewrite puts the same symbol back. We compared edit and sham on all 16 combinations of event, route and error bits.

| Matched edit compared with sham | Earlier note saved | Report generated from current log |
|---|---:|---:|
| Parcel destination changed | 16/16 | 16/16 |
| Recalled symbol changed | 0/16 | 16/16 |

If the initial log is correct 75% of the time and an independent transcription error occurs 25% of the time, an outside observer seeing a single ordinary episode has a 50% best chance of naming the program, given equal prior odds. On a single edited episode the best chance is 75%. The table above compares the **same underlying case** across two conditions, which gives the observer more information than one unpaired observation. The “saved note” originally derives from the same log in this example. A different response to an edit identifies when a copy was made, even when both answers ultimately share one source. [Finite probabilities and paired checks](verification.json) · [Lean proofs](../../../reproducibility/event_memory/EventMemory.lean)

## What happened in the assistant session?

The assistant first saw a board of 32 numbered sun or moon events. Each form then showed a working log, a later note and a routing rule. On half the forms the original also appeared inline. In the other half the earlier board remained available in the conversation. Both logs could contradict the board. First the assistant answered which bin the parcel reached. After all bin answers were committed, it named the original symbol on a reshuffled form and cited the relevant record. The scorer checked the bin and symbol against the event key without consulting the prose citations.

| Method on the same 32 episodes | Correct bin | Correct recollection | Both correct |
|---|---:|---:|---:|
| Observed assistant session | 32 | 32 | 32 |
| Read the original record | 32 | 32 | 32 |
| Use the working log for both | 16 | 16 | 16 |
| Use the later note for both | 16 | 16 | 16 |
| Use the working log for the bin and the note for recollection | 16 | 16 | 8 |

On the four episodes where both later records were wrong and there was no inline replay, the assistant recovered both answers on all four. Across 16 matched condition pairs with distinct episode IDs, neither answer changed when the working log changed. The assistant knew the design, could consult the earlier board and completed the task in one conversation. The prediction response itself also remained in context during recall. This was a change to displayed evidence. We did not edit the assistant's internal state. The lookup program accounts for the performance. [Original events](events.tsv) · [Predictions](prediction_answers.tsv) · [Accounts](recall_answers.tsv) · [All scored responses](scored.tsv)

## What the 5,000 phases measure

The model varies how often the original remains accessible, the accuracy of each later record, how often those records err together, and whether the evaluator knows how the symbol maps to a bin. Each of 1,000 parameter settings has five scored questions. Every answer is an exact fraction independently reconstructed by enumerating the possible worlds. The assistant's 32 observed episodes are a separate result. [Frozen design](../../../reproducibility/event_memory/PROTOCOL.md) · [Replication instructions](../../../reproducibility/event_memory/README.md)

For example, suppose both later records are 75% accurate with independent errors and there is no original to consult. Compare a program using separate records for its two answers with a program using the working log for both. Each individual answer is equally accurate under both programs. If the evaluator **knows the routing rule**, seeing both answers raises its best identification accuracy from 50% to **68.75%**. When that rule is hidden and randomly switches between episodes, the paired answers give **50%**. The programs did exactly the same things in both comparisons. Only the evaluator's access changed. Across the full design, the pair added information beyond the better single answer in 192 of 1,000 settings. Some parameter labels coincide at endpoints. That count describes this grid, not how common those settings are in nature. [Phases 85,695–85,704](../../../phases/085455-085704.md)

## What this changes in the lab

**Salt taste.** Compare ratings of an identical reference at the same trial position across rest schedules. A subtle problem remains: an early rest can still influence the later comparison. In a worked example with a four-point immediate recovery and a two-point lingering effect, the first matched comparison recovers four points, the second recovers two and their average gives three. Counterbalancing alone cannot remove a lingering effect. Keep the position-specific estimates and designate the first comparison in advance, or compare sessions with adequate recovery between them. These are constructed rating points. No additional tasting was conducted. [All schedule examples](transfer.json) · [Earlier taste-pilot design](../../taste_pilot_controls/README.md)

**Water simulations.** In the four archived sodium chloride runs, 132 five-picosecond windows with matching endpoint identities showed a water leave and return. Of those, only 60 (45.5%) also passed the requirement that a water be outside for two consecutive saved observations. Across the runs the counts were 14/30, 14/35, 18/34 and 14/33. This identifies a sensitivity to the measurement rule. It does not validate a chemical model in acetonitrile. A test of the C≡N spectral response still needs an independent measured spectrum from a specified mixture. The archive's simulated dielectric curves measure a different quantity. [Input counts and original water study](../../bridge_water/shell_identity/README.md) · [Spectrum provenance](../../../reproducibility/pair_lifetime/README.md)

**Human memory research.** McCloskey and Zaragoza (1985) changed the options on a recognition test after people received misleading information. Loftus, Schooler and Wagenaar (1985) discussed how test sensitivity and the response options could change what that experiment revealed. This suggests a concrete extension for UAD: offer a novel alternative as well as the originally observed and later suggested items, record uncertainty, and vary whether the original is available for lookup. The human papers were consulted after this grid was completed. Their experiments provide design context for a future test. [McCloskey and Zaragoza](https://pubmed.ncbi.nlm.nih.gov/3156942/) · [Loftus, Schooler and Wagenaar](https://labs.psych.ucsb.edu/schooler/jonathan/sites/labs.psych.ucsb.edu.schooler.jonathan/files/pubs/loftus_schooler_1985_-_fate_of_memory.pdf)

**Question that remains open.** Would the assistant still make the right prediction when the original event, the earlier conversation and the first answer are genuinely inaccessible at recall? Use fresh isolated contexts with externally controlled records, commit each prediction before scoring recollection, and give a blinded scorer only the event key, route and answer. Include a sham edit. Even a verified difference would establish what information each answer uses. The present tasks give us no measurement of felt experience.

## Browse the phases in order

| Phase records |
|---|
| [85,205–85,454](../../../phases/085205-085454.md) |
| [85,455–85,704](../../../phases/085455-085704.md) |
| [85,705–85,954](../../../phases/085705-085954.md) |
| [85,955–86,204](../../../phases/085955-086204.md) |
| [86,205–86,454](../../../phases/086205-086454.md) |
| [86,455–86,704](../../../phases/086455-086704.md) |
| [86,705–86,954](../../../phases/086705-086954.md) |
| [86,955–87,204](../../../phases/086955-087204.md) |
| [87,205–87,454](../../../phases/087205-087454.md) |
| [87,455–87,704](../../../phases/087455-087704.md) |
| [87,705–87,954](../../../phases/087705-087954.md) |
| [87,955–88,204](../../../phases/087955-088204.md) |
| [88,205–88,454](../../../phases/088205-088454.md) |
| [88,455–88,704](../../../phases/088455-088704.md) |
| [88,705–88,954](../../../phases/088705-088954.md) |
| [88,955–89,204](../../../phases/088955-089204.md) |
| [89,205–89,454](../../../phases/089205-089454.md) |
| [89,455–89,704](../../../phases/089455-089704.md) |
| [89,705–89,954](../../../phases/089705-089954.md) |
| [89,955–90,204](../../../phases/089955-090204.md) |

[Follow-up pilot using a trained network and a separately decoded retained state](../retained_state_pilot/README.md)
