# What do ions trigger, and what keeps a state going?

**UAD phases 205,205–305,204.** The strongest conclusion is about what we need to measure next. A voltage reading alone can hide different chemical conditions. A field can track a neuron even when it has no effect on that neuron. An electrical response can distinguish two mask delays without revealing what the viewer experienced. The next test needs measurements that separate these possibilities.

[Start at phase 205,205](../../phases/205205-206204.md) · [Plan, code and phase reader](../../reproducibility/ion_trigger/README.md) · [Last 1,000 questions](../../phases/304205-305204.md)

The count is 50 question templates applied across 10,000 settings. There are **100,000 computational comparisons** over two illustrative models and reused human EEG data. No new participants were enrolled. A counting correction pairs two versions of each dream calculation in the same row. Both are available. The field and third-chemistry examples are unnumbered follow-ups. The sphere chart and standard arithmetic gave the same ordering throughout. No validated consciousness test emerged.

## Five questions in plain language

| Question | What the evidence allows |
|---|---|
| Which ions enable a point of view? | Changes involving potassium, calcium and magnesium can influence arousal. No specific mixture has been shown here to produce experience. |
| When does an electrical response become experience? | A 100–140 ms signal carried information about the mask delay. This gives a time for a measured response. It leaves the onset of experience unknown. |
| Where does the perspective originate? | Much of the N2 result in the selected comparison depended on the shared voltage across sensors. These scalp recordings cannot locate an observer. |
| Why can people experience dreams? | Sleep can include internally generated experiences. Current sensory input, reported experience and remembered detail can come apart. A full explanation of how experience arises remains open. |
| Can a nonbiological system do the same thing? | A digital model can detect a crossing, preserve a state, forget a cue or retain information after the cue ends. Whether any of that feels like something is unanswered. |

### 1 · Chemical energy, ion movement and voltage

Cells spend chemical energy from ATP to maintain unequal concentrations of sodium and potassium. Opening channels allows charge to move along electrochemical gradients. Binding can change how readily a channel opens. These are distinct roles. Energy is a property of the chemical and electrical states involved. [Pump](https://www.ncbi.nlm.nih.gov/books/NBK537088/) · [Electrochemical work](https://www.ncbi.nlm.nih.gov/books/NBK27918/) · [Resting potential](https://www.ncbi.nlm.nih.gov/books/NBK10931/)

Ding and colleagues altered extracellular ion composition in mice. Wake-like or sleep-like activity shifted and could return toward the prior state after the intervention ended. This makes ongoing support a serious alternative to a one-time trigger. Their measures addressed arousal. The animals did not report subjective experience. [Study and Figure 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC5441687/#F5)

**Model example, phases 215,225–215,234.** Starting at −72.56 mV, three different changes produce the same limiting voltage. The first two were in the plan. The third tests whether a change in permeability could also fit.

| Change from baseline | Voltage | Reversible work per mole of pump cycles |
|---|---:|---:|
| Raise external K from 3.5 to 3.9 mM | −71.4387 mV | 44.64 kJ/mol |
| Raise external Na from 145 to 155 mM | −71.4387 mV | 45.71 kJ/mol |
| Change relative permeability from 0.04000 to 0.04277 | −71.4387 mV | 45.20 kJ/mol |

The two planned cases differ by **1.07 kJ/mol** in ideal transport work. The equality in voltage was constructed algebraically. Real energy expenditure also depends on how many cycles occur and on other cellular processes. With a 20 ms input and a 10 ms time constant, the K example reaches a 0.973 mV change, then retains 0.132 mV 20 ms after removal. Those times are model choices. [Three-way comparison](alternatives.tsv) · [Worked phases](../../phases/215205-216204.md) · [Model assumptions](../../reproducibility/ion_trigger/README.md)

**What if an element is missing?** A chemical bond can produce an unfamiliar compound or coordination complex. An element is defined by the number of protons in its nuclei. Chemical bonding leaves those numbers unchanged. The current EEG records contain no elemental analysis, and every voltage above can be reproduced using known ions. A concrete lead is zinc. Its regulation of a neuronal NMDA receptor can depend on the proximity of a transporter. That is an example of a known ion in a specific binding environment. It gives no evidence that zinc creates a perspective. [IUPAC definition](https://goldbook.iupac.org/terms/view/C01022.html) · [Zinc study](https://pubmed.ncbi.nlm.nih.gov/32937457/)

A chemistry follow-up should first ask whether a signal survives blanks, contamination checks, known isotope and molecular interferences, and independent replication. Measurements of total metal and chemical form answer different questions. Even a reproducible unexplained peak would need separate evidence of atomic number to support an element claim. [Methods for studying biological metals](https://www.ncbi.nlm.nih.gov/books/NBK569676/)

### 2 · Could electric fields feed back on nearby cells?

**Yes, under some conditions.** Neuronal currents generate fields. In rat cortical slices, researchers found that small field-induced voltage changes could influence spike timing. This interaction is called *ephaptic coupling*. The fluid around brain cells is an aqueous electrolyte. The proposed mechanism requires neither a new element nor a gas of free electrons and ions. There is no evidence for a special plasma phase in these data. This analysis addresses electric fields. It does not isolate magnetic contributions. [Rat study](https://pubmed.ncbi.nlm.nih.gov/21240273/) · [Origin of brain fields](https://pmc.ncbi.nlm.nih.gov/articles/PMC4907333/) · [Plasma in physics](https://www.energy.gov/science/doe-explainsplasma)

**Why a correlation cannot decide this.** Suppose a field F = ax + bh combines a measured input x and a hidden input h. Two hypothetical mechanisms predict the same spontaneous recording.

- The field affects the response, giving y = cx + gF + e.
- Common inputs alone drive the response, giving y = (c + ga)x + gbh + e.

Substituting F gives identical outputs. At an illustrative gain of 0.5 the field–response correlation was 0.650 in both. If an independent change d affects only the field, the predictions separate by gd. The simulated slopes were 0.5 and approximately zero. This difference is built into the assumptions. A real test must exclude direct effects of the intervention on the cells and recording equipment. [Twenty simulation checks](field.tsv) · [Lean identity](../../reproducibility/ion_trigger/Proofs.lean)

### 3 · What survives a change of task?

We used the [Cohen et al. condition averages](https://doi.org/10.1093/cercor/bhae415) already analyzed in [UAD](../eeg_no_report/README.md). A face was followed by a mask. Could we order the 33 ms and 67 ms delays from each new person's two average recordings? We learned a direction from 15 people doing one task and tested 25 others. In the ring task people watched for a ring and gave no face judgment on the analyzed trials.

![The early signal orders delays in 23 of 25 people. Removing the N2 mean reduces correct orders from 21 to 10.](ordering.png)

| Learned in → tested in | P1 | N2 | P3b | All three | Centered N2 map |
|---|---:|---:|---:|---:|---:|
| Face → face | 24 | 15 | 25 | 25 | 22 |
| Face → ring | 23 | 21 | 11 | 21 | 10 |
| Ring → face | 24 | 15 | 0 | 16 | 14 |
| Ring → ring | 23 | 21 | 14 | 24 | 16 |

All counts are out of 25. In face → ring, adding later windows to P1 gained one order and lost three. The difference was −8 percentage points, with a paired descriptive 95% interval from −24 to +8. For N2, removing the average across the 14 sensors gained two and lost 13 compared with the full map. The difference was −44 points [−68, −20]. The late P3b result of 0 in the reverse direction comes from a weak negative training contrast in the ring task applied to positive face-task contrasts. It does not imply an absence of awareness.

These are physical-condition averages. The earlier 15 were inferred by retained recording order. They helped define the original windows, and the earlier analysis reported discrepancies with the publication's adjacent tests. This is a new comparison on familiar data. [Counts and intervals](ordering.tsv) · [Paired differences](paired.tsv) · [Browse examples](../../phases/235205-236204.md)

### 4 · Dream experience and recall

A person can report an impression of dreaming without recalling details. The [DREAM collection](https://doi.org/10.1038/s41467-025-61945-1) permits us to separate those answers in two cohorts. Internal activity during sleep can accompany experience even with reduced external input. [Dreaming study](https://doi.org/10.1038/nn.4545)

We held out one whole person at a time. The fixed example used two consecutive 12-second windows. The question was whether adding O1 and C3 scalp EEG to the available sleep stage and eye activity improved forecasts of **any reported experience**. Lower error is better.

| Cohort | Reports / people | Reports of no experience | Context error | Add scalp | Add scalp with sphere |
|---|---:|---:|---:|---:|---:|
| Turku, REM | 133 / 18 | 3 from 2 people | 0.02963 | 0.02978 | 0.02973 |
| Oudiette/Lacaux, mostly awake | 235 / 62 | 7 from 6 people | 0.03290 | 0.03338 | 0.03327 |

**Neither addition improved on context in either primary example.** In the French cohort, predicting remembered content instead lowered ordinary error from 0.08245 to 0.08012, with a paired difference interval spanning zero. That cohort included many awake probes. These are rare negative reports and protocols differ. A low error for a common answer can be achieved just by predicting the base rate.

The square-root sphere forecast edged out the ordinary scalp forecast on the primary any-report comparisons, while both scored worse than context. Across all four endpoints and 2,000 primary settings, it had lower error in 1,165 and higher error in 835. That tally depends on the chosen grid. It supplies no independent trials or general advantage. [All fixed endpoints and uncertainty](reports.tsv) · [Previous coding work](../../notes/DREAM_PROBE_14159_15158.md)

### 5 · What could an artificial system reproduce?

A simple program can remember that a threshold was crossed. A second program can signal only while the current state is above threshold. For a rising cue both can look identical. After the cue ended, their outputs differed in 740 of 2,000 settings. This count reflects the chosen grid. In [phase 299,217](../../phases/299205-300204.md), the signal rose to 0.696 and fell to 0.150 against a threshold of 0.4. The stored flag remained on. The current-state flag turned off. A stored bit is evidence of a memory operation. We have no corresponding measure of a subjective viewer in this program or in an AI assistant.

## What would move this forward?

**First resolve the field question.** Look for existing simultaneous measurements of local voltage gradients, spiking and extracellular ion concentrations with an independently controlled change in the field. Compare a common-input explanation with a field-effect explanation on held-out intervention periods. Hold the incoming signal and ion measurements comparable. Require sham and recording-artifact checks. If the difference disappears under those checks, narrow the field claim.

**Then separate initiation from maintenance.** Compare matched initial responses to brief and maintained inputs. Track what happens after withdrawal, and whether different input patterns leave distinguishable traces. A passing result could establish persistence or a role for fields in timing. It would still leave open the question of experience.

**Keep the experience branch gated.** The relevant data would also need a measure of arousal, an experience report or independently validated proxy, and separate controls for attention, action and recall. A marker that tracks only arousal or task demands would fail that test. The current mouse, EEG and model results cannot be joined as if they came from the same individual. The origin of a point of view remains unresolved. [Related multi-theory study](https://doi.org/10.1038/s41586-025-08888-1)

[Follow-up on dream awareness, control and missing reports](../dream_control/README.md) · Phases 305,205–405,204.
