# Can a smaller record answer 1,000 different questions?

**Phases 19173–20172.** We fixed 1,000 questions and their decision rules on GitHub before scoring them. Each phase asks its own question about a specific observation, outcome and relationship. Of the 1,000 propositions, **240 received a yes, 653 a no, 13 tied and 94 had insufficient support**. Ten source settings and seven reusable designs supplied the evidence. The tests share data and assumptions. [Registered questions and rules](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/f698bdc12985322d6b17ffe6d5696e58a9731709) · [Individual results](../results/distinct_questions/tests.tsv) · [Download all eight-perspective cards](../results/distinct_questions/phase_cards.zip)

## What did the ions actually do?

**Moving closer helped a little. It did not guarantee a reunion.** We followed a sodium and its named nearest chloride from checkpoints when they were outside the 3.48 Å contact threshold. They made contact in the next two snapshots in **19 of 193 cases (9.8%)** when the distance had been decreasing and **4 of 55 (7.3%)** otherwise. Those four cases answer a different question definitively for this archive. Moving closer at the previous step was unnecessary for later contact. Another 174 cases show that it was insufficient. The snapshots are 10 ps apart and share one simulated trajectory. These proportions describe the selected checkpoints. [Frequency, phase 19174](../results/distinct_questions/by_domain/contacts.md#phase-19174) · [Necessity, phase 19179](../results/distinct_questions/by_domain/contacts.md#phase-19179) · [Sufficiency, phase 19184](../results/distinct_questions/by_domain/contacts.md#phase-19184)

**Knowing how many waters were present at both times changed the answer.** In phase 19298 we measured water identities in a cone around sodium pointing toward a named chloride. An exchange means that at least one water left and another entered, beyond any net change in the count.

| Waters in the cone now | Fewer than two earlier | At least two earlier | Change in exchange frequency |
| --- | ---: | ---: | ---: |
| Fewer than two | 80/136 (58.8%) | 56/112 (50.0%) | −8.8 percentage points |
| At least two | 80/178 (44.9%) | 129/143 (90.2%) | +45.3 percentage points |

This sign reversal concerns the identities in two recorded frames. Occupancy itself constrains which exchanges are possible. A physical explanation would need to account for that counting constraint and reproduce the pattern in another trajectory. [Phase 19298](../results/distinct_questions/by_domain/water.md#phase-19298) · [Original shell and identity definitions](ION_SHAPE_COMPRESSION_19168_19170.md)

**The pump supplied an example of how necessity differs from prediction.** Each of 58 qualifying contact-change checkpoints had at least one water contact. Across all 392 checkpoints with water contact, 334 had no qualifying change during the next five nanoseconds. The 58 checkpoints can share future events. The result applies to held-out simulation run 35 and its stated loss/return rules. [Phase 19378](../results/distinct_questions/by_domain/motor.md#phase-19378) · [Phase 19383](../results/distinct_questions/by_domain/motor.md#phase-19383) · [Source event definitions](../reproducibility/pump_state/PROTOCOL.md)

## One equation for this family of questions

For domain $d$, split $s$ and a fixed pattern $x$ of five yes/no observations, keep three integers. The first counts matching cases and each remaining integer counts how often one of the two outcomes occurred.

$$
C_{d,s}(x)=\sum_{i\in(d,s)}\mathbf{1}\{x_i=x\}\,(1,y_{i0},y_{i1}).
$$

Every registered decision is a function of this table. For a rate comparison, sum the matching counts and divide. For a guarantee, look for a nonzero exception count. For a forecast, estimate the two clue probabilities in calibration, then weight each possible squared error by the evaluation counts. Holding four clues fixed asks whether revealing the fifth leaves just one possible answer in each child group. The same reasoning applies to all seven designs. This is a use of contingency tables and sufficient summaries for specified questions. [Scoring rules](../reproducibility/distinct_questions/PROTOCOL.md) · [Compressed counts](../results/distinct_questions/compressed_cells.tsv)

**24,210 case rows reduced to 494 occupied groups** across the ten settings. The table takes 12,739 bytes as plain TSV. An independent scorer using only that table and the registered questions recovered every decision and support count. Rational comparisons are exact. Floating-point scores matched numerical tolerance. The full ledger preserves individual IDs for auditing. [Case ledger](../results/distinct_questions/case_ledger.tsv.gz) · [Independent scoring and finite-model checks](../reproducibility/distinct_questions/verify.py)

A new question can break the compression. Suppose two cases share the same clues. Their outcomes could be `00, 11` or `01, 10`. Both give the same three integers $(2,1,1)$. Ask “How many cases had both outcomes at once?” and the answers are one and zero. To answer that question from a summary, one more entry, $\sum y_{i0}y_{i1}$, suffices. To answer “Which case was it?” we need identifiers. This gives a concrete rule for evolving the representation when the research question changes. [Previous work on definitive answers](DEFINITIVE_ANSWERS_19172.md)

## Ordinary and spherical forecasts

A clue with $h$ events among $n$ calibration cases gives $p=(h+0.5)/(n+1)$. For two clue probabilities $p,q$, the ordinary forecast is $(p+q)/2$. The UAD sphere forecast is

$$
\sin^2\!\left(\frac{\arcsin\sqrt{p}+\arcsin\sqrt{q}}{2}\right).
$$

Both use the same two observations and calibration counts. Across **200** paired evaluation comparisons, sphere math had lower Brier error **102** times and ordinary math **98** times. The median absolute difference was **0.0000366 Brier units**. Ordinary beat the calibration-frequency baseline in 150 comparisons and sphere beat it in 149. Sphere won 18/20 on water exchange, 3/20 on the rotary pump and 2/20 on the visual reports. The shared panels and repeated endpoints limit what these win counts say about new data. Several panels describe an already-recorded or mathematically defined outcome, so “forecast” here means a held-out score and does not always mean prediction of a future event. [Evaluation results with all three scores](../results/distinct_questions/tests.tsv)

## Which questions gave a definitive answer?

All **100** proposed single-clue guarantees had at least one counterexample. Five of 100 proposed necessary conditions held for all applicable cases in their evaluation panels. Finding one counterexample settles a universal claim about a given panel. Observing no counterexamples among a finite set of recordings leaves open what would happen in another recording. For example, one EEG clue was present for all eight Finnish reports of dreaming without recalled content. Those eight reports give limited evidence for generalization. Neither the researchers nor participants measured the ion trajectories used in the other panels during these reports. This study does not establish a mechanism for consciousness. [Sleep phase 19628](../results/distinct_questions/by_domain/sleep.md#phase-19628) · [Human data sources and report definitions](DREAM_PROBE_14159_15158.md)

One answer does extend to every member of a stated mathematical model. In the three-state machines, all three states can share one answer at every future action word exactly when they do not already force opposite answers now. If they force opposite answers, the empty action word witnesses the conflict. Otherwise there is a reply that every state accepts now, and every action leads to a subset of those same states, all of which still accept that reply. The audit caught this exact complement between a clue and an outcome. Consequently the only successful fifth-clue resolution test settled all **12 of 12** eligible mixed groups. This is a structural result of these machine rules. [Phase 20022](../results/distinct_questions/by_domain/machine.md#phase-20022) · [Column audit](../results/distinct_questions/panels.json)

## Browse all 1,000 individual tests

Every linked setting has 100 numbered questions with its evidence. Each phase also has a separate runnable card covering Who, What, Where, Why, When, How, If and Can.

| Phases and source setting | Yes | No | Tie | Insufficient |
| --- | ---: | ---: | ---: | ---: |
| [19173–19272 · Salt-water contact](../results/distinct_questions/by_domain/contacts.md) | 28 | 66 | 0 | 6 |
| [19273–19372 · Hydration water exchange](../results/distinct_questions/by_domain/water.md) | 40 | 60 | 0 | 0 |
| [19373–19472 · Rotary pump](../results/distinct_questions/by_domain/motor.md) | 15 | 59 | 2 | 24 |
| [19473–19572 · Human visual reports](../results/distinct_questions/by_domain/vision.md) | 23 | 77 | 0 | 0 |
| [19573–19672 · Human dream reports](../results/distinct_questions/by_domain/sleep.md) | 25 | 39 | 0 | 36 |
| [19673–19772 · Simulated ion-pair lifetimes](../results/distinct_questions/by_domain/lifetime.md) | 19 | 77 | 0 | 4 |
| [19773–19872 · Membrane networks](../results/distinct_questions/by_domain/membrane.md) | 10 | 89 | 1 | 0 |
| [19873–19972 · Compatible circular directions](../results/distinct_questions/by_domain/circle.md) | 7 | 71 | 2 | 20 |
| [19973–20072 · Three-state machines](../results/distinct_questions/by_domain/machine.md) | 25 | 63 | 8 | 4 |
| [20073–20172 · Fault-tolerant questions](../results/distinct_questions/by_domain/probes.md) | 48 | 52 | 0 | 0 |

A tie is an equality or boundary under the registered score. Insufficient means a required group lacked support. The seven designs test a higher rate, necessity, sufficiency, joint enrichment, a sign reversal, a spherical-versus-ordinary score difference or resolution after four other observations. Shared data, overlapping time windows, cohort differences and constraints built into the models matter when interpreting the 1,000 answers. No multiple-comparison significance claim was made. [Counts by test design](../results/distinct_questions/kind_summary.tsv) · [Reproduction guide and source definitions](../reproducibility/distinct_questions/README.md)
