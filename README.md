# Unbounded Aspect Dynamics (UAD)

**Public research documentation and reproducibility workspace — staged release, version 0.1 (December 2026)**

> **Research status:** exploratory, primarily mathematical and computational, **not peer reviewed**. We have **not** discovered a validated consciousness detector, a novel law of physics, or a new fundamental branch of mathematics. No biological mechanism of phenomenal consciousness has been established. The reports and scripts include **successful tests, failed ideas, and counterexamples**.

[Browse published phases through 2,609,739,619 in numerical order](phases/README.md)

**Latest study** · [What can an outside observer infer about a point of view?](results/outside_observer/README.md) · [All 101 answers](phases/outside_observer/README.md)

## Research fields and discoverability

**Consciousness science · cognitive and computational neuroscience · EEG and brain-signal analysis · temporal neural dynamics · mathematical modeling · dynamical systems · causal inference · philosophy of mind · open science · reproducible research.**

See [20 suggested GitHub repository Topics](TOPICS.md). These classifications describe the **questions, methods, and intended tests**, not evidence that a new consciousness mechanism has been discovered.

## Research conversation archive

[Browse the research conversation archive](archive/README.md) for the recovered Phases 13–28 transcript, Phases 39–47 excerpts, Phase 48 exchanges and remaining gaps.

## Research question

Can the **temporal and causal organization** of neural and molecular activity explain measurable evidence of conscious perception beyond instantaneous neural-state measurements, adequate conventional history-based models, attention, memory, stimulus strength, and response biases?

The broader philosophical question is whether consciousness is a **process, a property of a process, a relation, or something else**. Our equations represent competing possibilities; they do **not** assume that describing a neural process proves the existence of subjective experience.

### Working representation

For a time interval `[t₀,t₁]`, UAD uses a *structured, multi-aspect notation* such as

\[
\Xi^{\langle V\rangle}_{[t_0,t_1]} = \langle X,\mathcal P,H,M,N,E,K,R,\chi_{?}\rangle.
\]

`X`: measurable state; `𝒫`: processes/trajectories; `H`: history; `M`: molecular variables; `N`: neural variables; `E`: energy-related measures; `K`: causal relationships supported by interventions; `R`: perceptual or experiential reports; `χ?`: phenomenal experience, unresolved. `V` is a verification record labeling observations, inferences, models and unknowns. This is **notation for defined measurements and hypotheses**, not an independently validated physical equation.

## What has actually been done?

| Evidence level | Status |
|---|---|
| Exact algebraic toy constructions, counterexamples, and synthetic-model checks | Completed in various historical phases; inspect per-phase assumptions |
| Synthetic stress tests (directionality, leakage, controls, causality, mathematical sufficiency) | Completed in various phases, often finding important limitations |
| Human experiment **event-log metadata** audit | Completed for 22 accessible development records of EEG dataset `ds005273` (Phase 41) |
| Human participant EEG **waveform** work by UAD | The no-cue development analysis covers 24 recordings. Fixed 10 Hz phase did not improve out-of-participant prediction beyond the power and task baseline. |
| Molecular–neural causal intervention experiment or new human experiment | **Not performed** |
| Independently validated consciousness theory or novel mathematics | **Not established** |

The Phase 41 metadata audit found 8,294 stimulus-present trials labeled reported-seen or reported-unseen across 22 accessible development event records, with 739 experimental trials lacking one of the response labels accepted by the original authors' preprocessing script. These are *quality-control observations*, not neural results. Phase 48 reports EEG phase-vs-power prediction scores. UAD-specific features remain untested against a full-history baseline.

## Critical test

Use real existing EEG and predeclared participant-level splits to compare:

1. Stimulus, behavioral and present-state baseline;
2. Conventional models with equivalent temporal information (including adequate full-history models);
3. Compact UAD-inspired temporal and causal descriptors;
4. Time-shuffled, reversed, label-shuffled, artifact and negative controls.

Evaluate generalization on participants held out during model design, calibration and threshold selection, using the **same information access** and comparable model complexity. Differences in reports can be affected by attention, confidence, motor behavior or memory. Neural correlations or computational information measures do **not** establish subjective consciousness or physical causation.

A candidate feature is rejected or narrowed if it fails strong conventional models and preregistered controls. Details in [`notes/PHASE_40_PROTOCOL.md`](notes/PHASE_40_PROTOCOL.md), [`notes/PHASE_41_RESEARCH_REPORT.md`](notes/PHASE_41_RESEARCH_REPORT.md) and [`RESEARCH_STATUS.md`](RESEARCH_STATUS.md).

[**Ion-family register · 27,013 source records**](results/ion_registry/README.md) contains 4,015 named chemical or spectroscopic groupings and the definitions of the two simulated source families, Aster and Birch.

## Phase reports in numerical order

### Phase 42: testing compatibility with established physics

An optional spacetime-geometry and stress-energy block can be added to UAD as a **bookkeeping extension**, provided the physical variables satisfy standard general relativity. A reproducible Schwarzschild clock calculation recovers the established gravitational redshift with **no UAD-specific correction**. This does **not** establish controllable spacetime warping or consciousness changing external physical outcomes.

- [Phase 42 physical-consistency report](notes/PHASE_42_REALITY_WARPING_COMPATIBILITY.md)
- [Phase 42 Python sanity check](reproducibility/phase42_relativity_bridge.py)

### Phase 43: testing a controlled gravity-source prediction

A theoretical **1,000 kg movable spherical source** was compared at two positions, 1 m and 3 m from a pair of detector sites separated by 0.1 m. Standard physics predicts a **1.11128 microGal modulation** in the two-point radial acceleration difference, and a much smaller gravitational clock-rate difference (\(6.75\times10^{-26}\) fractional rate in the near configuration).

- [Read Phase 43 feasibility and falsification protocol](notes/PHASE_43_CONTROLLED_GRAVITY_FEASIBILITY.md)
- [Run Phase 43 Python source](reproducibility/phase43_lab_gravity_feasibility.py)
- [Inspect numeric result record](results/phase43_lab_gravity_feasibility.json)

**These are calculations, not lab measurements or a UAD-specific gravitational effect.** This extension currently offers a way to record and analyze known physics, not a new mechanism for changing spacetime or evidence of consciousness controlling matter.

### Phase 44: phasing and the mechanism question

**Neural phase** is a plausible, measurable contributor to neural excitability and perceptual reporting, but **synchrony is not equivalent to consciousness**. Mathematical counterexamples show that perfectly phase-locked sensors can merely share a common source. Existing anesthesia studies also show that unconsciousness can coexist with increased connectivity in some frequencies and regions.

**Quantum tunneling** is a separate microscopic phenomenon; it does not establish human passage through solid matter or a mind-driven modification of physics. The phase extension is **exploratory** and does not change the frozen Phase 40–41 EEG confirmation plan.

- [Phase 44 research report](notes/PHASE_44_PHASING_AND_CONSCIOUSNESS.md)
- [Phase 44 reproducible mathematical counterexamples](reproducibility/phase44_phasing_counterexamples.py)
- [Phase 44 numerical output](results/phase44_phasing_counterexamples.json)

**Not yet performed:** real EEG waveform testing of the new phase features, causal interventions showing awareness-dependent phase effects, or any test of direct phenomenal experience.

### Phase 45: neural phase versus causal mechanism

**New causal-identifiability checks:** Two exactly constructed models predict the **same** phase-proxy/perceptual-report observations (including 80% Bayes-optimal classification accuracy), while predicting **different outcomes under hypothetical phase interventions**. A second model demonstrates that randomized stimulation which changes phase and alpha power together cannot identify a uniquely phase-mediated effect. A third test shows that **noncausal preprocessing can turn a completely uninformative prestimulus signal into a false 100%-accurate predictor**.

- [Phase 45 report, counterexamples, and exploratory analysis design](notes/PHASE_45_CAUSAL_PHASE_IDENTIFIABILITY.md)
- [Phase 45 executable exact causal tests](reproducibility/phase45_causal_phase_identifiability.py)
- [Phase 45 generated toy-model results](results/phase45_identifiability_results.json)

**Data access progress:** Public metadata for near-threshold visual detection dataset [ds006171](https://nemar.org/dataset/on006171) were inspected; actual EEG waveforms and individual trial outcomes were **not** analyzed. Its published 2024 paper reported an alpha-phase null under the studied conditions, making any UAD secondary analysis **exploratory**, not a newly blind preregistered test. No biological mechanism of phenomenal experience has been identified.

### Phase 46: integrity audit of real human experiment event records

An exploratory review of the **first 24 development participants** in public EEG study ds006171 accessed **70 recording event TSVs** and identified **25,190 stimulus-present trials**, including **3,629 with missing derived seen/unseen labels**. **3,610** of those missing-label trials have a single same-trial raw seen/unseen response marker that may permit recovery **only after validating the experiment's codebook**. No human EEG waveforms were analyzed, and subjects 25–36 remain uninspected.

The complete-case seen fraction is **47.96%**, but its purely logical missing-data bounds are **41.05% to 55.45%**, emphasizing why a trial-label integrity check matters before testing neural-phase hypotheses. We have requested clarification from the original research group.

- [Phase 46 empirical QC report](notes/PHASE_46_REAL_EEG_EVENT_INTEGRITY.md)
- [Phase 46 standard-library Python audit](reproducibility/phase46_event_qc.py)
- [70-file QC summary and source hashes](results/phase46_development_qc_summary.json)
- [Missing-label sensitivity bounds](results/phase46_missingness_sensitivity.json)
- [Four-file BIDS sample-index format check](results/phase46_sample_index_spotcheck.json)
- [Single-recording EEG download and alignment plan](notes/PHASE_46_WAVEFORM_ACCESS_PLAN.md)

**Status:** New public metadata analysis, **not** a new neural/subjective consciousness observation or a refutation of the authors' reported alpha-phase null.

**Focused no-cue supplement:** A separate development-only audit confirms the broad study's **6,788 labeled stimulus-present trials**, and finds a descriptive **+14.44 percentage-point median higher-minus-lower contrast seen-rate difference** across 48 participant/visual-field strata (43 positive, 3 negative, 2 ties). This is a stimulus-strength/reporting association, **not** evidence of causal neural phase or phenomenal consciousness.

A post hoc source check found **7,536/7,536 matching subjective-response fields and raw response markers**; **2,051 of 2,059 apparently missing fields** nonetheless have a raw 124/125 marker. Each of eight affected subjects has one initial marker gap, after which later explicit fields remain blank. These labels were **not** backfilled; author confirmation is pending.

- [Focused real behavioral audit](notes/PHASE_46_REAL_BEHAVIORAL_AUDIT.md)
- [Cross-audit reconciliation](notes/PHASE_46_CROSS_AUDIT_RECONCILIATION.md)
- [No-cue source and tests](reproducibility/phase46_audit_nocue.py)
- [No-cue contrast/QC result summary](results/phase46_nocue_development_summary.json)
- [Post hoc concordance summary](results/phase46_marker_concordance_summary.json)

### Phase 46: real behavioral response reconstruction

Using public event files from the OpenNeuro **ds006171** dataset, we audited **25,190 stimulus-present trials across 70 task recordings** for development participants 01–24. Initially, **3,629 stimulus rows had no visible/unseen label** in their summary field. Crucially, a separate response-event field gave **3,610 candidate recoverable labels** using trial-number-matched codes 124 (seen) and 125 (unseen). All **21,561 existing labels agreed with their recorded response event**, leaving **19 without a unique matching marker**. These two fields come from the same underlying recording, so this is an internal consistency check, not independent replication. The candidate labels are **not added to the locked Phase 46 primary analysis** until author-confirmed alignment.

**Correction to initial audit:** The 3,629 initially blank stimulus-row entries must not be described as 3,629 absent human responses; most have intact response-event markers. This is **behavioral event-file quality control**, not analysis of the underlying EEG waveforms or any proof of the origin of consciousness. The 25–36 held-out group remains uninspected.

- [Original Phase 46 frozen event-integrity report](notes/PHASE_46_REAL_EEG_EVENT_INTEGRITY.md)
- [Phase 46 post-hoc candidate label-recovery addendum](notes/PHASE_46_EVENT_LABEL_RECOVERY_AND_SDT_READINESS.md)
- [Validated recovery summary](results/phase46_response_recovery_summary.json)
- [Reproducible Python event-label reconstruction script](reproducibility/phase46_recover_event_labels.py)
- [Earlier missingness audit retained for provenance](results/phase46_development_summary.json)

Cue/catch code definitions, photodiode corrections, and unusual `sample` column encoding need further independent confirmation before a real neural-phase analysis.

### Phase 47: distinguishing sensory discrimination from decision bias

A new **exploratory analysis of real public behavioral event records** (not EEG waveforms) compared the **no-cue and informative-cue** visual-detection tasks in **23 eligible development participants**. Using the provisional response-event crosswalk and documented target-absent codes, participant-mean standard signal detection quantities were:

| Metric | No cue | Informative cue |
|---|---:|---:|
| Detection hit rate | 47.21% | 49.08% |
| False-alarm rate | 7.30% | 8.37% |
| Sensitivity, d-prime | 1.429 | 1.438 |
| Criterion, c | 0.785 | 0.742 |

The descriptive paired d-prime contrast was +0.0085, with a participant-bootstrap interval **[−0.1834, +0.2166]**. No convincing task difference or neural-phase effect should be inferred from these non-confirmatory behavioral summaries. **Adaptive contrast, task design and order, missing tasks, and candidate label reconstruction prevent a causal interpretation.** The locked Phase 46 primary data-selection rules remain intact.

- [Phase 47 research report and scientific caveats](notes/PHASE_47_SIGNAL_DETECTION_AND_NEURAL_MECHANISMS.md)
- [Phase 47 exploratory analysis specification](notes/PHASE_47_SDT_ANALYSIS_PLAN.md)
- [Phase 47 participant-level numeric output](results/phase47_sdt_behavioral_sensitivity.json)
- [Phase 47 reproducibility script](reproducibility/phase47_behavioral_sdt.py)

Phase 47 used behavioral event records. Researchers are invited to challenge the event alignment and methods before interpreting the output.

### Phase 48: first raw EEG waveform pilot

The [development waveform feasibility audit](notes/PHASE_48_WAVEFORM_FEASIBILITY.md) opened the raw ds006171 sub-01 no-cue recording, verified 1,249 of 1,253 event rows, and extracted prestimulus coefficients on 399 trials. The subsequent [24-participant development analysis](notes/PHASE_48_DEVELOPMENT_ALPHA.md) found no predictive improvement from adding the fixed 10 Hz phase measure. The final holdout remains untouched.

### Phase 49 development result

A second timing check added 28 trials across 24 participants. The 10 Hz phase-by-target term again gave no average predictive gain. [Report and reproducible results](notes/PHASE_49_TIMING_SENSITIVITY.md).

### Phase 50 development result

A person-specific 10 Hz phase model learned from early trials did not improve average prediction on later visual reports across 24 participants. The [report on the individual-core hypothesis](notes/PHASE_50_INDIVIDUAL_CORE.md) explains how the identity comparison differs from evidence about a private point of view.

### Phase 51 behavioral result

On 4,320 change trials, 24 participants pressed only the replacement pedal 49.4% of the time and both pedals 39.4% of the time. The [action-revision report](notes/PHASE_51_ACTION_REVISION.md) compares this instructed switch with published evidence on choosing a detour to the same destination.

### Phase 52 trial-history result

After a change cue, the next correct ordinary response was 63 ms slower on average across 24 participants. The [trial-history analysis](notes/PHASE_52_TRIAL_HISTORY.md) estimates carryover through three trials and explains which conclusions would require a delayed learning test.

### Phase 53 route-choice result

In a published 88-person experiment, at least 34 people changed their first choice when a different route became best and kept their familiar choice in control. The [paired-choice analysis](notes/PHASE_53_ROUTE_CHOICE.md) shows exactly what can be recovered from the two published totals.

### Phase 54 core or process

A man with documented loss of both insulae could still describe what he felt. The [core-or-process analysis](notes/PHASE_54_CORE_OR_PROCESS.md) tests which anatomical claim this rules out and identifies the observation that would distinguish a fixed core from activity sustained by different tissue.

### Phase 55 experience across sleep and waking

A lucid dreamer answered a question during sleep and recalled it on waking. The [continuity analysis](notes/PHASE_55_DREAM_CONTINUITY.md) uses the recorded exchanges and a four-cue calculation to distinguish evidence of memory across an interval from evidence of uninterrupted experience.

### Phase 56 temporal limits of continuity evidence

A dreamer could trace an infinity sign with their gaze. The [continuity analysis](notes/PHASE_56_CONTINUITY_LIMITS.md) shows how observation timing limits the length of a missed pause and what it would take to bound total time without experience.

### Phase 57 electrodes, energy and memory

The [electrode and memory analysis](notes/PHASE_57_ELECTRODES_ENERGY_AND_MEMORY.md) examines what a sensor reads, how a physical store can gain and lose energy, and which details of a remembered image can be recovered.

### Phase 58 cluster turnover and memory

The [turnover model](notes/PHASE_58_CLUSTER_TURNOVER.md) calculates how a cluster can keep producing material as its size declines, how continuous and intermittent turnover can give the same size trace, and when replacements preserve a pattern.

### Phase 59 pineal gland hypothesis

The [pineal evidence check](notes/PHASE_59_PINEAL_HYPOTHESIS.md) compares the change in evening melatonin after gland removal with patients' continued ability to report their experiences, and examines how a motor command reaches a muscle.

### Phase 60 distributed network hypothesis

The [network analysis](notes/PHASE_60_DISTRIBUTED_NETWORK.md) compares evidence from adults with one functioning cerebral hemisphere and from cortical responses in three states of unresponsiveness.

### Phase 61 response order and dream reports

The [scalp EEG pilot](notes/PHASE_61_RESPONSE_ORDER.md) tests whether response order adds information beyond the number and identity of responding areas. Only one of 13 recordings yielded an order, leaving the matched-spread question open.

### Phases 62–71, network timing and dream reports

The [ten-phase synthesis](notes/PHASE_71_NETWORK_EVIDENCE.md) brings together pulse-response reliability under sedation, a dream-report audit, and an independent laboratory test of a home-trained recall model. The [phase index](PHASE_INDEX.md) links to each report and its reproducible calculations.

### Phase 72, dream communication and later memory

The [crossed dream experiment](notes/PHASE_72_DREAM_RESPONSE_AND_MEMORY.md) pairs answers during REM sleep with later memory for the same question. It sets out competing predictions for EEG anomalies, network timing and sensory surprise, and includes a synthetic check of what the analysis can distinguish.

### Phases 73–82, experience, action and memory

The [Phase 82 synthesis](notes/PHASE_82_WHAT_CONSCIOUSNESS_IS.md) compares word decisions and later memory in sleep, visual content during a different waking task, and changes in face perception during a clinical intervention. It also computes how much the sleep data can tell us about experience under different assumptions. Each of the ten reports links to its code and numerical results. [Phase index](PHASE_INDEX.md)

### Phases 83–97, from ions to reported experience

The [Phase 97 synthesis](notes/PHASE_97_CONTENT_AND_TIMING.md) follows a signal from modeled ion currents to human reports of changing visual perception. It compares repeated-session behavior, intracranial recordings, and held-out EEG predictions during rivalry and physical replay. The red-apple example distinguishes identifying a color from the experience of seeing it. [Individual reports and calculations](PHASE_INDEX.md)

### Phases 98–147, what changes a perspective and what makes one possible?

The [Phase 147 synthesis](notes/PHASE_147_PERSPECTIVE.md) follows two questions from a remembered hue to a silent patient's ability to follow commands. It combines analyses of color matching, visibility ratings, body ownership, sleep reports and EEG with evidence from lesions and stimulation. Each phase links its data or published counts, calculation and result. [Phase index](PHASE_INDEX.md) · [Reproduce the 50 phases](reproducibility/PERSPECTIVE_SERIES.md)

### Phases 148–247, is consciousness synergy in action?

The [Phase 247 synthesis](notes/PHASE_247_SYNERGY_IN_ACTION.md) tests Joe Lewis’s hypothesis against changes in perceived speech, state-dependent brain networks and predictions of dream reports. Each of the 100 phases includes its calculation, result, and limits. [Phase index](PHASE_INDEX.md) · [Reproduce the series](reproducibility/ACTION_SERIES.md)

### Phases 248–347, what does timing change about experience?

The [Phase 347 synthesis](notes/PHASE_347_TIMING_AND_EXPERIENCE.md) follows the timing hypothesis from hearing syllables and counting flashes to cortical perturbation, learning and dream recall. Published condition means, original response files and original EEG have distinct roles in the analysis. [All phases](PHASE_INDEX.md) · [Reproduce the 100 calculations](reproducibility/TIMING_SERIES.md)

### Phases 348–349, how do brain cells coordinate electrical activity and energy use?

Measurements in the same four mice show that neuronal ATP fell while slow-wave EEG activity rose during sleep onset. In 52 people with severe brain injury, glucose uptake and EEG supplied partly complementary information about bedside responsiveness. The human tests took place on different days. [Cellular timing](notes/PHASE_348_ENERGY_TIMING.md) · [Human data and model comparison](notes/PHASE_349_METABOLISM_AND_EEG.md)

### Phase 350, what changes when a glimpse is scored as unseen?

In 6,079 masked-word trials, the fraction counted as seen shifted by 27.6 percentage points when the same reports were required to contain identifiable detail. The calculation also shows how to compare the angular size of a target across viewing distances. [Measurement, equations and limits](notes/PHASE_350_DISTORTION_AND_OBSERVATION.md)

### Phase 351, from early neural networks to the digital fly

A fly brain model identified 10 of the 14 tested cell types whose activation produced a feeding movement. The phase traces the early neural machines, compares predictions with living flies and examines how later simulations turn neural signals into visible movement. [Historical sources, experimental comparison and calculation](notes/PHASE_351_DIGITAL_FLY.md)

### Phase 352, linking EEG events to behavioral reports

In 22 development recordings from ds005273, 12,960 EEG trial outcomes agreed with the behavioral logs after matching on stimuli and timing. All 731 matched code-58 trials lacked a valid visibility report. [Paired audit and participant 27](notes/PHASE_352_BEHAVIOR_EEG_ALIGNMENT.md)

### Phases 353–652, comparing an assistant’s answers with human responses

Across 300 items, one assistant matched the most frequent sentence ending 49 times in 60 and chose the majority lottery option 53 times in 60. On one image it answered “frog” while all 50 human observers answered “cat.” A separate cross-tabulation of 6,079 masked-word trials connects human decisions with what people reported seeing. [Analysis and all 300 phases](notes/ASSISTANT_HUMAN_353_652.md) · [Item-level data](results/assistant_human/comparisons.tsv)

### Phases 653–952, from noticing a flash to identifying a feature

At shared contrast and masking delay, 20 observers averaged 94.4% correct at locating a word and 61.3% at judging letter case during a reported glimpse. A second study measured orientation decisions on seen and unseen trials. A paired EEG pilot and a blinded assistant benchmark examine what follows from agreement in behavior. [Results, figure and all 300 phases](notes/GLIMPSE_653_952.md)

### Phases 953–1252, how much does the first visual answer leave out?

When a picture's outline and surface suggested different objects, the assistant initially named the outline on 79 of 100 images. Human observers named it on 77.4% of judgments. Asking for the surface produced a larger difference across the two viewing protocols. [Results, example picture and all 300 phases](notes/CUE_CONFLICT_953_1252.md)

### Phases 1253–1352, what can someone recover after the display disappears?

After a cue switched the feature to recall, people still reported the target bar’s color and tilt above a location-guessing baseline. A separate masked-word experiment measured what a later spoken clue changed about word identification, physical detail and subjective ratings. [Findings, source-file audit and all 100 phases](notes/AFTER_DISPLAY_1253_1352.md)

[**Read the full research summary through Phase 1352**](notes/UAD_RESEARCH_SUMMARY_1_1352.md) for the strongest human results, the performance of the neural and assistant benchmarks, and the evidence for the consciousness hypothesis.

### Linked phase reports

[**Phase 1353 · The equation is the answer**](notes/PHASE_1353_SPHERICAL_DNE.md) develops a spherical relation for DNE and tests an added rotation rule against a flat prediction.

[**Phases 1354–1453 · What stays the same on the DNE sphere?**](notes/SPHERICAL_DNE_1354_1453.md) compares four transfers across human experiments and derives the circles that keep a measured reading fixed.

[**Phase 1454 · What consciousness is, and what this assistant’s code can tell us**](notes/PHASE_1454_CONSCIOUSNESS_AND_ASSISTANT_CODE.md) compares causal human evidence, a fresh assistant test and inspectable code.

[**Phases 1455–2454 · What gives a system a point of view?**](notes/POINT_OF_VIEW_1455_2454.md) tests bodily ownership, reports after awakening, and interventions in the public gpt-oss attention code alongside fresh assistant judgments.

[**Phases 2455–3454 · How much of a point of view fits in 256 bits?**](notes/REFINING_DNE_2455_3454.md) tests observer-specific memory, a new probability-sphere equation, and a precise link between sphere angles and public attention code.

[**Phases 3455–3954 · Can two perspectives be interconnected?**](notes/INTERCONNECTED_PERSPECTIVES_3455_3954.md) compares standard and spherical math on human confidence forecasts, shared input and directed communication.

[**Phases 3955–5554 · Can a large ion grouping give rise to smaller ones?**](notes/IONS_ACTION_3955_5554.md) tests material ancestry, ion properties, local signaling and forecasts of human experience reports. Each phase includes seven perspective questions.

[**Phases 5555–7054 · Can detached ions form another large cluster?**](notes/GROWTH_5555_7054.md) compares published axon angles, calibrated material labels, finite-supply growth and causal links between nested systems using standard and UAD sphere math.

[**Phase 7055 · Can the sphere track material that disperses and re-forms?**](notes/PHASE_7055_MATERIAL_TRACKING.md) tests a measured mineral tracer, simulated material histories, sampling gaps and false alarms.

[**Phases 7056–10055 · Ion families, human calcium routes and pump energy**](notes/ION_ROUTES_7056_10055.md) tests family discrimination, influence after separation and whether observed paths can distinguish a responsive rule from fixed playback.

[**Phase 10056 · The local view from a sodium ion**](notes/PHASE_10056_ION_POINT_OF_VIEW.md) compares four ways to distinguish three positions occupied by the same species in published pump structures.

[Phase 10057 · Two readings of an ion site](notes/PHASE_10057_DUAL_TENSOR_WIDTH.md) combines UAD Dual Numerical Equivalency with the three-site geometry of the OpenAI tensor preprint.

[Phase 10058 · Forecasting sodium contact loss](notes/PHASE_10058_FORECASTING_ION_CONTACT_LOSS.md) tests whether water contacts, rotation and energy predict what happens next in a bacterial rotary pump.

[Phases 10059–13058 · When does sodium actually leave?](notes/PUMP_SERIES_10059_13058.md) compares 50 simulated pump runs, site dissociation and physical exit, and an independent light-driven pump experiment.

[Phases 13059–14058 · Does hydration help predict which ion leaves?](notes/CHANNEL_EXIT_13059_14058.md) tracks individual sodium and potassium ions and nearby water in independent channel simulations.

[Phases 14059–14158 · What does a dream report measure?](notes/DREAM_CODING_14059_14158.md) uses two original study protocols to test how missing distinctions about dream recall change EEG forecast rankings.

[Phases 14159–15158 · Can EEG distinguish a forgotten dream from a report of no experience?](notes/DREAM_PROBE_14159_15158.md) compares verified Finnish REM EEG and French daytime recordings with explicit experience-without-recall labels.

[Phases 15159–16158 · How long do two ions stay paired?](notes/ION_PAIR_LIFETIMES_15159_16158.md) compares published dielectric studies and 1,000 known-lifetime simulations using ordinary and spherical rate profiles.

[Phases 16159–17158 · Ion-pair clocks and seen/unseen reports](notes/KINETICS_VISIBILITY_16159_17158.md) compares 500 chemistry simulations and 500 recorded visual trials using two author teams’ public task definitions.

[Phases 17159–17166 · Can sphere math predict ion-contact duration?](notes/NACL_CONTACTS_17159_17166.md) tests later sodium chloride contacts and the effect of missed separations between snapshots.

[Phase 17167 · What happens between an ion’s detachment and return?](notes/PHASE_17167_ION_RETURNS.md) follows individual cluster reunions and the return of protein contact in a known rotary pump.

[Phases 17168–18167 · Does motor rotation predict sodium contact return?](notes/PUMP_STATE_17168_18167.md) compares 1,000 cross-run forecasts with two independent light-pump current traces.

[Phases 18168–19167 · Could ions help make an experience possible?](notes/FOCAL_VIEW_18168_19167.md) follows individual salt-water partners and compares one person's reports across closely matched visual trials.

[Phases 19168–19170 · What can we compress without losing the answer?](notes/ION_SHAPE_COMPRESSION_19168_19170.md) compares ion shapes and water exchange, publishes a verified archive of all 735 earlier result files and solves two periodic grids of over two million equations each.

[Phase 19171 · How many readings prove that one answer is impossible?](notes/QUESTION_CODES_19171.md) derives limits for circular and spherical measurements and checks one compression rule on six kinds of public data.

[Phase 19172 · Can a question have a definitive answer?](notes/DEFINITIVE_ANSWERS_19172.md) compares witnesses, counterexamples, ranges and follow-up measurements in the water-exchange, pump and visual records.

[Phases 19173–20172 · One question and one individual test per phase](notes/DISTINCT_QUESTIONS_19173_20172.md) reports all 1,000 decisions. Grouping 24,210 cases into 494 rows preserved every registered score.

[Phases 20173–23172 · Four tests and a conclusion for each of 3,000 questions](notes/QUESTION_SERIES_20173_23172.md). Starting with this batch, each primary research question has its own series of tests and a published conclusion. [Browse the 3,000 series](results/question_series/README.md)

[Phases 23173–26172 · Joe’s question tree](notes/QUESTION_TREE_23173_26172.md) applies Who, What, Where, Why, When, How, If and Can to 3,000 four-check series. The water-exchange relationship recurred in independently generated sodium coordinates. [Browse every phase](results/question_tree/README.md) · [Question-tree perspectives on the two-sip experiment](reproducibility/question_tree/TEACHING.md)

[Phases 26173–29172 · Can ion hydration predict a sensory report?](notes/ION_EXPERIENCE_26173_29172.md) includes paired saltiness ratings from 68 people, a proof of the missing molecular link and a runnable design for testing it. [Browse all 3,000 phases](results/experience_bridge/README.md)

[Phases 29173–32172 · Predicting water turnover from one snapshot](notes/FIRST_SNAPSHOT_29173_32172.md) tests which water will leave, compares sphere and standard forecasts, and carries two frozen models into an independent bulk-salt trajectory. [Browse the 3,000 phases](results/first_snapshot/README.md)

[Phases 32173–33172 · Water that leaves sodium and comes back](notes/MATCHED_WATER_32173_33172.md). Four independently started simulations show how much exchange a slower recording interval misses. [Contribute a check or citation](https://github.com/DioExodus99/unbounded-aspect-dynamics/issues/7)

[Phases 33173–36172 · Does a shared water leave sodium sooner?](notes/BRIDGE_WATER_33173_36172.md) Four new simulations, a human salt-rating control analysis, and [twelve Lean proofs of spherical DNE and its limits](reproducibility/lean/README.md).

[Phases 36173–46172 · Can a tasting signal predict a change in reported saltiness?](notes/TASTE_SIGNAL_36173_46172.md) Paired human recordings and ratings, participant-held-out prediction, a second odor task and two new Lean proofs. [Browse 10,000 phase records](results/taste_signal/README.md)

[Phases 46173–46182 · Salt delivery, reporting, and conscious sensory access](results/taste_awareness/README.md) Ten distinct questions, two participant-held-out analyses and [two prospective experiments](reproducibility/taste_awareness/LAB_DESIGNS.md).

[Phases 46183–46192 · Shared water, salt recognition and perceived intensity](results/bridge_and_pungency/README.md) follows 1,926 molecular episodes and compares two distinct taste measurements in 68 people.

[Phases 46193–46197 · Five controls for the salt-timing pilot](results/taste_pilot_controls/README.md) tests timing, memory of the beginning, apparatus signals and the effect of missing choices in 20 design checks.

[Phases 46198–50197 · When people remember tasting salt](results/taste_repeats/README.md) compares 30-second delivery programs with reports from 149 consumers, including four repeated mixtures and held-out predictions.

[Phases 50198–50199 · Any identical starts followed by different salt?](results/taste_branches/README.md) Five pairs of recipes had identical seven-second starts. Later co-ingredients changed in all five. A second branch checks which early salt reports recurred across recipes.

[Phase 50200 · When programmed salt stays the same](results/taste_branches/fixed_salt/README.md) pairs individual beginning and finish reports and compares them with an identical-program repeat.

[Phases 50201–55200 · Can sweetness predict saltiness?](results/taste_branches/direction/README.md) adds a first-tasting clue to a repeat forecast and tests what happens when the two descriptors swap roles.

[Phases 55201–55202 · Predicting a fourth salt rating](results/taste_branches/reference_ratings/README.md) and [phases 55203–55204 · Following individual waters around sodium](results/bridge_water/shell_identity/README.md) test what repeated observations can reveal in two distinct archives.

[Phases 55,205–60,204 · Can naming salt alone predict what someone reports in a mixture?](results/taste_branches/recognition/README.md)

[Phases 60,205–65,204 · Same total salt, different timing and background](results/taste_branches/redistribution/README.md)

[Phases 65,205–70,204 · When the picture changes, does the answer follow?](results/assistant_comparison/report_replay/README.md)

[Phases 70,205–75,204 · Whose earlier view determines where they search?](results/assistant_comparison/witness_history/README.md)

[Phases 75,205–80,204 · When a witness hears something they never saw](results/assistant_comparison/testimony/README.md)

[Phases 80,205–85,204 · When does a second witness add evidence?](results/assistant_comparison/source_origins/README.md)

[Phases 85,205–90,204 · Which record guides prediction and recollection?](results/assistant_comparison/event_memory/README.md)

[Phases 90,205–95,204 · Can the end of a sip give away the beginning?](results/taste_branches/endings/README.md)

[Phases 95,205–105,204 · Separating a strong beginning from a weak ending](results/taste_branches/correction/README.md) · [Revised Experiment A](reproducibility/taste_correction/PILOT.md)

[Phases 105,205–205,204 · What can still fool the salt-timing experiment?](results/taste_branches/stress/README.md) · [Bench checks and open decisions](reproducibility/taste_stress/BENCH.md)

## Data and independent research

- EEG dataset: *Neural representation of consciously seen and unseen information*, OpenNeuro `ds005273`; [NEMAR mirror](https://nemar.org/dataset/on005273), DOI `10.82901/nemar.on005273`; originally released under CC0. **Raw participant EEG waveforms are not included here.**
- COGITATE: preregistered adversarial comparisons of consciousness theories. We cite the study as an independent reference, **not** evidence validating UAD.
- Previous study reports cite published neuroscience; those sources are distinct from our synthetic experiments and have not all been independently reanalyzed.

## Repository contents — verified public release

This is a **staged release**. The following are currently published and publicly readable:

| Location | Contents |
|---|---|
| [`notes/`](notes/) | original and newly added Markdown research notes, including Phases 40–45 |
| [`reproducibility/`](reproducibility/) | Python experiments and independent checks from Phases 30–45; Phase 45 contains exact synthetic causal counterexamples |
| [`PHASE_INDEX.md`](PHASE_INDEX.md) | Index of recovered historical phase materials |
| [`REVIEWER_BRIEF.md`](REVIEWER_BRIEF.md) | Concise review questions for independent scientists |
| [`RESEARCH_STATUS.md`](RESEARCH_STATUS.md) | Evidence levels and known limitations |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | How to submit corrections or critical reviews |

**Not yet uploaded to GitHub:** The complete collection of 42 historical ZIP packages, 18 PDF reports, and associated CSV/JSON outputs is preserved in a separate local master archive, but is *not available through this GitHub repository yet*. Please do not interpret references to these original packages as links to uploaded data. The repository contains **no actual human EEG waveforms**.

## Open technical questions for independent reviewers

- Can a direction-sensitive feature add out-of-sample information beyond **full** conventional state-history models, without information leakage?
- Which perception and no-report controls can separate awareness from stimulus strength, attention, confidence and reporting?
- Does a temporal marker generalize across laboratories, participants, sleep, anesthesia, and recording modalities?
- Which interventions would identify **causal necessity** of any candidate mechanism rather than correlations caused by common inputs?
- Does this physical model predict any experimentally distinguishable result related to conscious experience, or does it merely re-encode existing dynamics?

We welcome detailed criticism and counterexamples via GitHub issues. Do not upload identifiable participant data, private lab files, or unpublished collaborators' work without permission.

## Attribution, licensing and transparency

Research assembled and coordinated by **Joe Lewis**, with substantial AI assistance in mathematical model generation, experimental-code drafting and literature synthesis. Independent verification remains essential. Individual scripts and reports retain their original provenance. **No license granting broad reuse has yet been chosen**; see [`LICENSE_NOTICE.md`](LICENSE_NOTICE.md). Repository publication does not imply endorsement by any researcher contacted by email.

## Phases 205,205–305,204 · Do ions start a state or help sustain it?

[Chemical energy, fields, visual EEG, dream reports and memory](results/ion_trigger/README.md) · [Replay and evidence checks](reproducibility/ion_trigger/README.md)

Different ion conditions produced the same voltage in a model. The early EEG response distinguished physical delays across tasks. Two additional scalp electrodes did not improve forecasts of an experience report in the primary comparisons. These 100,000 overlapping comparisons leave the origin of a point of view open.

## Phases 305,205–405,204 · Can a person experience a dream without directing it?

[Dream recognition, control, timing and recall](results/dream_control/README.md) · [Test of selective control](reproducibility/dream_control/TEST.md) · [Code and verification](reproducibility/dream_control/README.md)

Planning and carrying out an intention can move in opposite directions in people's ratings. The evidence supports distinguishing those abilities. The onset of spontaneous imagery, the cause of experience and a minimum number of layers remain unresolved.

## Phases 405,205–905,204 · Can a missing answer mislead us about control?

[Results and human check](results/control_design/README.md) · [Worked example](phases/595205-605204.md) · [First phase](phases/405205-415204.md) · [Last phase](phases/895205-905204.md) · [Reproduce the study](reproducibility/control_design/README.md)

The counting unit changes here. Each phase is a simulated five-observation experiment with 100,000 cases. The 500,000 designs share 50 families and a common model. Including answer availability helped when it was informative and stable. Swapping the two response rates reversed that benefit. The revised sphere score failed the planned test for consistent improvement against both benchmarks. The existing human report data cannot tell which cause changed a person's imagery.

## Phases 905,205–1,005,204 · What if every measured voluntary signal is absent?

[Evidence and limits](results/silent_state/README.md) · [Phase 1,000,000](phases/silent_state/Million.md) · [First block](phases/silent_state/0905205-0915204.md) · [Final block](phases/silent_state/0995205-1005204.md) · [Code and proof](reproducibility/silent_state/README.md)

A published question-by-question table shows that an initially uninformative response can be followed by either a yes or a no. In 100,000 further computational experiments with 100,000 cases each, two silent worlds exchanged the meanings of all surviving observations. No fixed decision rule can guarantee better than chance across that pair. The premise is a deliberately hard model test. The direction of real human signals remains an empirical question.

## Phases 1,005,205–6,005,204 · When can disagreement help?

[Results and EEG reanalysis](results/orientation/README.md) · [First block](phases/orientation/1005205-1105204.md) · [Phase 6,000,000 and final designs](phases/orientation/5905205-6005204.md) · [Plan, math and replay](reproducibility/orientation/README.md)

Five million configurations share one simulation model. Three local references can agree or disagree in an informative way even when their common direction is unknown. A correction improved on the separate reference in 609,600 designs under the assumed fault. All those gains became losses when that fault was absent. In a separate EEG reanalysis, physical timing predictions depended on the calibration task. No silent person's experience was identified.

## Phases 6,005,205–36,005,204 · When should a warning change a decision?

[Results and EEG check](results/fault_check/README.md) · [First block](phases/fault_check/06005205-06605204.md) · [Last block](phases/fault_check/35405205-36005204.md) · [Methods and replay](reproducibility/fault_check/README.md) · [Interactive reader](results/fault_check/Explorer.html)

In 30 million variants of one model, a warning helped identify paired errors. A total of 5,779,500 settings passed the initial joint test. All assumed zero false alarms. None preserved the clean-case score once the false-alarm probability rose by 6.25 percentage points. In earlier human EEG data, the proposed warning never improved the count of correct timing decisions across the four task comparisons. Experience remains unmeasured.

## Phases 36,005,205–136,005,204 · Can a warning protect every subgroup?

[Results and EEG check](results/quality/README.md) · [First block](phases/quality/036005205-037005204.md) · [Phase 100,000,000](phases/quality/099005205-100005204.md#phase-100000000--reliability-profile-63994795) · [Last block](phases/quality/135005205-136005204.md) · [Methods and replay](reproducibility/quality/README.md) · [Interactive reader](results/quality/Explorer.html)

Across 100 million profiles of one simulated model, protecting the average passed the primary test 85,419,647 times. Of those, 31,708,677 included a loss in at least one subgroup. Protecting each subgroup passed 84,513,500 times. Neither exact rule retained the guarantee in all four further tests. A new search using all seven changed environments in advance found 17,797,715 solutions, each with a subgroup loss. Reanalysis of existing human EEG found no change in physical timing accuracy. Subjective experience remains unmeasured.

## Phases 136,005,205–1,052,093,593 · Can a weak finish reveal a strong opening?

[Findings](results/recovery/README.md) · [Ordered blocks](phases/recovery/README.md) · [Methods and replay](reproducibility/recovery/README.md)

Of 622,627 pairs matched on ending, starting level and switching, 18,448 met the target without lag. None met the full screen. The long-wait answer alone made the same classifications as the joint rule.

## Phases 1,052,093,594–1,152,093,593 · Can two controls separate location from cue copying?

[Findings](results/visual_control/README.md) · [Ordered blocks](phases/visual_control/README.md) · [Methods and replay](reproducibility/visual_control/README.md)

The assumed mix of common and independent noise admitted 410,788 passes. None reached all three accuracy requirements under independent noise alone.

## Phases 1,152,093,594–1,785,194,878 · Does a finer grid help at a fixed duration?

[Findings](results/duration/README.md) · [Ordered blocks](phases/duration/README.md) · [Methods and replay](reproducibility/duration/README.md)

The fixed-duration filter bound rules out a full pass. Stretching the timing produced two 21-slot candidates at ±15% calibration perturbations. They had the same difference trace. Neither survived ±20%.

## Phases 1,785,194,879–2,041,194,878 · Whose information determined the answer?

[Findings](results/observer_access/README.md) · [Ordered blocks](phases/observer_access/README.md) · [Methods and replay](reproducibility/observer_access/README.md)

The two optimal decisions were unchanged by a hidden message in 1,141,760 of 2,560,000 starting scenes. A rule-based solver and one assistant session both solved the 48 original demonstration cases. Neither result establishes subjective experience.

### One release, four grids

The update adds 1,905,189,674 verified simulated settings and 196,549,598,617,600 indexed paired cases. The two timing grids share a response model. Many settings generate identical laws. The numbers measure computational coverage, without increasing the biological sample. See the [release audit, controls and limits](results/sensory_review/README.md) and [four companion studies](reproducibility/viewpoint_lab/README.md).

## Phases 2,609,739,519–2,609,739,619 · The outside observer

[Answer and findings](results/outside_observer/README.md) · [101 questions in order](phases/outside_observer/README.md) · [52-page PDF](results/outside_observer/Questions.pdf) · [Methods and replay](reproducibility/outside_observer/README.md)

Can an outside observer establish what an internal point of view requires? Perfect recall of three left or right observations requires eight distinguishable states across a delay when the question comes later and all alternative routes are closed. Allow an external record and the internal requirement changes. The result concerns access to information. The physical conditions required for subjective experience remain open.

The main answer and 100 follow-ups include 404 checks. They reuse existing simulations and human summaries alongside proofs and constructed examples. A separate comparison tested 101 model pairs with 100,000 synthetic cases each. The ordinary and spherical rules agreed on all 60,600,000 paired decisions across six conditions, as predicted for these symmetric pairs. The [numbering gap](PROVENANCE_AND_GAPS.md#outside-observer-numbering) separates this set from the earlier public index.
