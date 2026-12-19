# Research status and claim boundaries

[Browse the numbered phase records](phases/README.md) · [Which open questions now have answers?](results/question_audit/README.md)

## Established within mathematical models
- State aggregation can discard histories; equally expressive full-state mathematics recovers them.
- Matched observational distributions can arise from distinct causal structures; appropriately grounded interventions can separate specified models.
- Higher-order information synergy can occur when individual channels carry no predictive information.
- Temporal direction and reversibility may be measurable features but are **not universal criteria for consciousness**.
- The proposed UAD compact representations have **not** consistently outperformed equally informed conventional mathematical representations.

## Biological evidence actually accessed
- Reviewed independent peer-reviewed experiments and openly released metadata.
- Phase 40 reconstructed experimental event codes from the published authors' script for one public visual-perception EEG dataset.
- Phase 41 audited 22 accessible participant event logs. Phase 40/41 did **not** analyze raw EEG waveforms from the participants, only event metadata and software fixtures.

## Unresolved
- Whether consciousness is best understood as a process, property, relation or another kind of phenomenon.
- Whether any proposed UAD feature is necessary, sufficient or specific to conscious perception.
- How to validate in systems unable to give reliable experience reports.
- Whether the research introduces a mathematically novel structure beyond established vector, tensor, state-space and causal models.

## Preprint/paper status
This repository is not a published peer-reviewed paper, not an OSF preregistration, and not an empirical finding about biological consciousness. A GitHub repository by itself does not validate the results.

## New work: Phases 42–45

- **Phase 42:** General-relativity/quantum-physics compatibility is a notational consistency extension, not a verified new gravitational, quantum or consciousness mechanism.
- **Phase 43:** A movable 1,000 kg laboratory-mass model predicts a roughly 1.11128 microGal differential-gravity modulation from standard Newtonian gravity. This was a numerical feasibility check, **not a performed experiment or a UAD-specific effect**.
- **Phase 44:** Exact phase-locking and WKB tunneling counterexamples document where claims about neuronal synchrony, tunneling and consciousness would be unjustified. No real EEG phase results were obtained.
- **Phase 45:** Exact causal-graph examples show observationally identical phase/report distributions with different hypothetical intervention effects. A randomized-stimulation counterexample does not identify uniquely phase-mediated behavior if phase and power always co-vary; an acausal-filter fixture can leak post-event signal into a falsely successful prestimulus prediction. These are **synthetic tests**.
- **Public dataset metadata newly checked:** OpenNeuro ds006171 / NEMAR on006171, whose published 2024 paper reported alpha-power effects but no alpha-phase detection effect in its studied tasks. Thirty-six participant directories, task and event definitions, photodiode correction, contrast and channel metadata have been inspected; **no participant-level EEG signals or trial outcomes were analyzed**. A secondary analysis would be exploratory, not an untouched confirmation.
- **External review:** [Phase 45 independent technical question](https://github.com/DioExodus99/unbounded-aspect-dynamics/issues/3).

## Historical status through Phase 45

**Version:** Research status through Phase 45 (December 6, 2026). No independent peer review or completed raw human EEG waveform analysis.

## Phase 46 — real event-data QC, not neural modeling

- Inspected only ds006171 subjects 01–24, **70 available** task event records. Subjects 25–36 remain reserved and unexamined.
- Among 25,190 stimulus-present trials, **3,629 lack derived 0/1 visibility labels**; 3,610 have exactly one same-trial raw 124/125 response trigger candidate requiring author/codebook reconciliation.
- Complete-case reported-seen proportion **47.96%**; extreme missing-outcome bounds **41.05%–55.45%**, which are **not** statistical confidence intervals.
- The BIDS event codebook lists generic Gabor codes whereas noninformative-cue event files use additional target/catch codes. This discrepancy requires clarification before cross-condition comparisons.
- **Four-file sample-index spot-check:** 309 of 6,608 optional `sample` entries are nonnumeric in the public TSV representations. This may be a metadata export/rendering issue; it does **not** establish raw EEG waveform corruption. Cross-check photodiode timestamps and source BDF before extracting phase.
- **No participant EEG waveform data have been analyzed** in Phase 46, and the dataset authors' published alpha-phase null remains the existing empirical benchmark.
- [Research report](notes/PHASE_46_REAL_EEG_EVENT_INTEGRITY.md) and [data QC summary](results/phase46_development_qc_summary.json) provide source attribution.

- **Additional no-cue contrast audit:** 48 participant × visual-field strata, 43 higher-contrast halves with higher seen-report frequency; median descriptive difference +14.44 percentage points. This is not a randomized contrast effect or measurement of phase.
- **Post hoc no-cue raw response check:** explicit subjective fields matched same-trial 124/125 markers for all 7,536 jointly coded trials. Of 2,059 missing derived fields, 2,051 still had one raw response marker; 8 had none, each at the start of a longer missing-field run. No missing labels were imputed or primary outcomes altered. [No-cue research supplement](notes/PHASE_46_REAL_BEHAVIORAL_AUDIT.md); [cross-audit reconciliation](notes/PHASE_46_CROSS_AUDIT_RECONCILIATION.md).
- **Convergence:** independent event-counting approaches agree on the 6,788 no-cue present labeled trials; both analyze the same source dataset, so this is not independent human experimental replication. The original published phase-null result remains unchallenged by EEG data here.

## Phase 46 — corrected public behavioral event audit

- On OpenNeuro ds006171, **70 available task event tables** from development participants 01–24 contain **25,190 stimulus-present trial records**.
- Although **3,629** stimulus rows initially lacked 'subjective_r', response triggers **124/125** matching the same trial number recover **3,610** of them, leaving **19 genuinely unresolved under the specified reconstruction rule**. All **21,561** prepopulated labels matched the uniquely identified response marker. The initial missingness counts must not be mistaken for missing human responses.
- The separate event 'sample' field has mixed/non-numeric representations. Noninformative cue event codes and photodiode timing must be author-confirmed before waveform processing.
- **No EEG waveforms have been analyzed** and no causal role of alpha phase or physical mechanism of phenomenal consciousness has been demonstrated. Test subjects 25–36 remain untouched.
- [Full Phase 46 report](notes/PHASE_46_EVENT_LABEL_RECOVERY_AND_SDT_READINESS.md) and [auditable corrected output](results/phase46_response_recovery_summary.json).

## Phase 47 — behavioral sensitivity and criterion are not neural phase

- Public ds006171 **development** behavioral records (participants 01–24) underwent a separate **post-hoc signal-detection sensitivity analysis** under the provisional 124/125 response-trigger crosswalk. The original Phase 46 frozen primary sample is unchanged.
- **23 paired participants**, with both no-cue and informative-cue tasks, had sufficient documented catch (31/32) and stimulus-present reports for standard loglinear signal-detection estimates.
- Participant-mean **d-prime 1.429 vs 1.438**, and **criterion 0.785 vs 0.742** for no-cue and informative tasks, respectively. Mean paired d-prime difference **+0.0085**, descriptive 95% participant-bootstrap interval **[−0.1834, +0.2166]**; criterion difference **−0.0430**, interval **[−0.1257, +0.0414]**. These are **non-confirmatory descriptive metrics**, with adaptive stimulus contrast, task confounds and response-marker codebook uncertainty.
- **No raw EEG waveforms, neural phase, neural causal interventions, or phenomenal experience measures** were analyzed. This cannot establish an attention effect or consciousness mechanism.
- [Phase 47 report](notes/PHASE_47_SIGNAL_DETECTION_AND_NEURAL_MECHANISMS.md) and [underlying result JSON](results/phase47_sdt_behavioral_sensitivity.json).

## Status through Phase 247

The [current synthesis](notes/PHASE_247_SYNERGY_IN_ACTION.md) documents raw EEG and behavioral reanalyses, comparisons of published fMRI maps, and exact counterexamples. Changing visible speech cues changed reports of the same recorded sound. A proposed two-channel interaction failed to improve prediction in the primary held-out EEG comparisons. The causal mechanism of subjective experience remains open. The [phase index](PHASE_INDEX.md) and [reproduction guide](reproducibility/ACTION_SERIES.md) link the complete calculations.

## Status through Phase 347

Changing the timing between a sound and a visual event changes reported content in multiple tasks. Published cortical interventions add evidence for a role of the left posterior superior temporal sulcus in a particular speech illusion. A tested pairwise EEG timing statistic showed mixed held-out results for dream recall. The studies leave the origin of subjective experience open. [Evidence, alternatives and next discriminating test](notes/PHASE_347_TIMING_AND_EXPERIENCE.md) · [Reproduction guide](reproducibility/TIMING_SERIES.md)

## Status through Phase 349

Direct mouse recordings support a relationship between neuronal ATP and changing electrical activity across sleep onset, with distinct time courses across metabolic, vascular and activity indicators after stimulation. Human PET and EEG modestly improved classification of bedside signs in one exploratory model. The human measurements were acquired on different days, leaving moment-to-moment coordination and its relation to subjective experience open. [Mouse measurements](notes/PHASE_348_ENERGY_TIMING.md) · [Human measurements](notes/PHASE_349_METABOLISM_AND_EEG.md)

## Status through Phase 350

The same set of reports yielded 77.5% with at least a glimpse and 49.9% with at least some identifiable detail. What counts as a positive result therefore depends on which report distinctions the model retains. The analysis supplies no answer to whether mathematics can explain subjective experience itself. [Equations and behavioral data](notes/PHASE_350_DISTORTION_AND_OBSERVATION.md)

## Status through Phase 652

A single assistant’s frozen answers were scored on 300 items drawn from five public human datasets. Agreement varied by task and stimulus. The 300 comparisons measure outputs. A separate human analysis relates reported glimpses to word detection and letter-case judgments. The evidence leaves the proposed biological origin of subjective experience open. [Synthesis and limitations](notes/ASSISTANT_HUMAN_353_652.md) · [Observed responses](results/assistant_human/assistant_responses.tsv)

## Findings through Phase 952

Finding a flashed stimulus and recognizing a feature separated within each of 20 human observers. A visually matched grating analysis retained a 42.1-point tilt-accuracy gap between reports of seeing and not seeing. Five-person EEG sensitivity checks leave the direction of the proposed coordination effect unresolved. [Synthesis and limitations](notes/GLIMPSE_653_952.md)

## Findings through Phase 1352

The [full research summary](notes/UAD_RESEARCH_SUMMARY_1_1352.md) compares the human, neural and assistant results, including the shape–texture and after-display studies.

## Findings through Phase 1453

Spherical DNE represents a constant second reading by a family of circles. A free-axis rotation transferred less accurately than a flat rigid fit in each of four human experiments. [Equations, results and noise checks](notes/SPHERICAL_DNE_1354_1453.md)

## Findings through Phase 1454

The current assistant and a deterministic pixel reader produced identical reports on 16 images. This gives an exact example of the limits of inferring a private experience from agreement on a task. [Definition, human evidence and code comparison](notes/PHASE_1454_CONSCIOUSNESS_AND_ASSISTANT_CODE.md)

## Findings through Phase 2454

Timed touch changed reported bodily ownership; code interventions isolated which selected source reaches an attention output. Sleep EEG power products did not consistently predict both affirmation and detail across studies. [Results, limits and 1,000 numbered records](notes/POINT_OF_VIEW_1455_2454.md)

## Findings through Phase 3454

At 16 stored observers, widening a clean associative memory from 32 to 256 bits raised exact pose recovery from 7.86% to 69.24%. The sphere-angle equation predicted source effects in 128 public attention probes. A square-root probability sphere improved one sleep-study transfer and tied the other, missing the predeclared two-direction criterion. The origin of subjective experience remains open. [Report, comparisons and 1,000 records](notes/REFINING_DNE_2455_3454.md)

## Findings through Phase 3954

Partners’ reported confidence distributions converged more in the joint-decision condition relative to their own isolated baselines. Arithmetic pooling gave slightly better forward forecasts than the sphere in both tasks. In the simulation, identical outputs arose with and without a directed connection. Direct bit counts and sphere angles agreed under intervention. These measurements leave the existence of a literal shared subject unresolved. [Report and 500 phased results](notes/INTERCONNECTED_PERSPECTIVES_3455_3954.md)

## Findings through Phase 5554

Matched simulations produced identical daughter ion counts from different origins. Source labeling and interventions separated fragmentation, recruitment, mixed ancestry and common drive. Local ion conditions and pulse timing changed network responses. Signed temporal ordering of scalp EEG did not improve report predictions across both cohorts and both endpoints. The origin of subjective experience remains unresolved. [Results, sources and limits](notes/IONS_ACTION_3955_5554.md)

## Findings through Phase 7054

UAD sphere math stabilized direction forecasts across angular origins. Ordinary circular statistics matched that result. Material labels distinguished simulated ion turnover, and a finite-supply model allowed both fragment growth and new assembly. Neither the biological angle measurements nor the simulations establish the material ancestry of a brain cluster or consciousness at a larger scale. [Results and tests](notes/GROWTH_5555_7054.md)

## Findings through Phase 7055

On 5,120 fresh simulated histories, accounting for variable strength and timing raised probability-sphere recovery to 95.84%. A conventional likelihood model that averaged across those variations reached 97.73%. A measured algal tracer series and an exact identity counterexample distinguish tracking a tagged population from following an individual ion. [Phase 7055](notes/PHASE_7055_MATERIAL_TRACKING.md)

## Findings through Phase 10055

A species-selective reporter identified source families above chance when their compositions differed. In matched-composition controls an independent parent marker was needed. The study also reconstructs human calcium disposition and separates joint pump movement, energetic feasibility and the limits of prediction. [Full evidence and limitations](notes/ION_ROUTES_7056_10055.md)

## Findings through Phase 10056

Three local landmark distances identified the registered sodium site in 21 of 21 non-template positions across seven pump chain models. Both UAD spheres and both ordinary metrics matched. Uniform distance scaling leaves both sphere points unchanged. This analysis measures physical surroundings, while subjective experience remains untested. [Phase 10056](notes/PHASE_10056_ION_POINT_OF_VIEW.md)

## Findings through Phase 10057

[Phase 10057 · Two readings of an ion site](notes/PHASE_10057_DUAL_TENSOR_WIDTH.md) identified 21/21 previously evaluated pump positions, tying ordinary distances. In an angular control the neighborhood proportions stayed fixed while one triangle width increased by 0.366 Å.

## Findings through Phase 10058

[Phase 10058 · Forecasting sodium contact loss](notes/PHASE_10058_FORECASTING_ION_CONTACT_LOSS.md) compares future contact-loss forecasts between two published simulated release tracks. The water-versus-protein contact angle beat training prevalence on both runs. Additional features failed to improve both directions.

## Findings through Phase 13058

[Phases 10059–13058 · When does sodium actually leave?](notes/PUMP_SERIES_10059_13058.md) found 12 of 13 binding/dissociation events at 20° to below 40°, a region containing 42.8% of sampled time. Early rotation failed to beat event frequency on average. A geometric control revealed that the proportional sphere reading is sensitive to proximity.

## Findings through Phase 14058

[Phases 13059–14058 · Does hydration help predict which ion leaves?](notes/CHANNEL_EXIT_13059_14058.md) found that hydration improved position-based forecasts of departure from a 1 nm channel region in three of four within-species comparisons. Repeated visits by a few ions limit generalization to other trajectories or whole-pump exit.

## Findings through Phase 14158

[Phases 14059–14158 · What does a dream report measure?](notes/DREAM_CODING_14059_14158.md) shows that 70 of 308 Zhang/Wamsley records leave an experience-without-recall judgment unresolved. Either model could rank first in 40 of 50 comparisons under the allowed labels. The stage/eye baseline gave the lowest recalled-content error in both primary cohort transfers.

## Findings through Phase 15158

[Phases 14159–15158 · Can EEG distinguish a forgotten dream from a report of no experience?](notes/DREAM_PROBE_14159_15158.md) found 22 impressions of dreaming among 32 reports without content. Two scalp EEG readings did not improve on sleep stage and eye activity consistently across the two cohorts.

## Findings through Phase 16158

[Phases 15159–16158 · How long do two ions stay paired?](notes/ION_PAIR_LIFETIMES_15159_16158.md) found sphere recovery within a factor of two in 135/200 moderate-interference simulations, versus 137/200 for ordinary fitting. Identical relaxation spectra can arise from different breakup lifetimes when rotation and the association constant are unknown. The experimental paper checks reconstruct fitted quantities and supply no independently observed breakup times.

## Findings through Phase 17158

[Phases 16159–17158 · Ion-pair clocks and seen/unseen reports](notes/KINETICS_VISIBILITY_16159_17158.md) — Both representations recovered the model lifetime in all 40 primary cohorts. Across two open vision datasets, the task condition improved forecasts of reported visibility and the choice of geometry had little effect.

## Findings through Phase 17166

[Phases 17159–17166 · Can sphere math predict ion-contact duration?](notes/NACL_CONTACTS_17159_17166.md) found a primary mean error of 0.85 ps for ordinary fitting and 1.21 ps for the sphere. For 224 matched cluster entries, inspecting every 10 ps increased the mean time to first recorded separation from 6.72 to 14.55 ps.

## Findings through Phase 17167

[Phase 17167 · What happens between an ion’s detachment and return?](notes/PHASE_17167_ION_RETURNS.md) found single-ion clusters on both sides of 15 of 23 first splits. In two selected pump runs, a tracked sodium regained a protein contact after 14 of 16 interruptions.

## Findings through Phase 18167

[Phases 17168–18167 · Does motor rotation predict sodium contact return?](notes/PUMP_STATE_17168_18167.md) found that the frequency baseline beat both full return models. An exploratory interruption-age rule performed better in both runs, although its longest group comprised just two ongoing interruptions.

## Findings through Phase 19167

[Phases 18168–19167 · Could ions help make an experience possible?](notes/FOCAL_VIEW_18168_19167.md) found 45 contacts with a named chloride versus 146 with any chloride across 500 simulated checkpoints. In a separate visual study, 407 of 919 closely matched within-person pairs gave different reports. The human study supplies no ionic measurements, and neither branch showed a consistent forecast advantage for sphere math.

## Findings through Phase 19170

[Phases 19168–19170 · What can we compress without losing the answer?](notes/ION_SHAPE_COMPRESSION_19168_19170.md) found replacements in 170 of 218 equal-count primary checkpoints. The improvement in contact forecasts did not repeat on the other 673 cases. The public results archive saved 54.1% and the trajectory saved 82.8% with exact recovery.

## Findings through Phase 19171

[The question-dependent compression study](notes/QUESTION_CODES_19171.md) verified exact minima for specified readouts and found that retaining the entire sodium contact replay requires 3,957 codes for 4,021 states. A geometric derivation gives a finite conflict bound on a circle and no uniform bound on a two-sphere at the same ±120° tolerance. Mathematical priority is unestablished.

## Findings through Phase 19172

[Phase 19172 · Can a question have a definitive answer?](notes/DEFINITIVE_ANSWERS_19172.md) found that the number of replaced waters was determined by a pair of counts in 44 of 500 primary checkpoints. Measuring overlap resolved all 500. At ±25°, the pump angles admit a definite range with multiple fitting representatives.

## Findings through Phase 20172

[The 1,000-question study](notes/DISTINCT_QUESTIONS_19173_20172.md) returned 240 affirmative decisions, 653 negative, 13 ties and 94 with insufficient support. A 494-row table preserved all registered decisions. Across 200 paired comparisons the spherical midpoint had lower evaluation error 102 times and the ordinary midpoint 98 times.

## Findings through Phase 23172

[The 3,000-question series](notes/QUESTION_SERIES_20173_23172.md) includes 12,000 checks. The water-occupancy rule survived matching and single-case removal within the original trajectory. Spherical pooling improved both losses in both directions for 143 of 600 series. Overall, 416 series passed all four checks and 1,306 gave mixed results.

## Findings through Phase 26172

[The 600 question trees](notes/QUESTION_TREE_23173_26172.md) include 3,000 conclusions, 12,000 checks and 24,000 perspective questions and answers. In the independent sodium trajectory the late high-occupancy difference was +28.1 percentage points and the within-ion comparison gave +15.2 points. These are simulation-derived hydration results.

## Findings through Phase 29172

[The ion and experience study](notes/ION_EXPERIENCE_26173_29172.md) found a positive high-minus-low saltiness rating difference in all 68 participants in the prespecified control comparison. The present molecular and sensory studies have no same-trial local hydration measurement. An exact counterexample and prospective paired-study analysis specify the unresolved link.

## Findings through Phase 32172

The primary starting-distance clue ranked waters at 51.7% in the NavMs sodium cone. A nearby-water clue in the full shell improved forecasts inside NavMs, then performed worse than starting occupancy in every time block of the independent bulk simulation. [Full findings and next work](notes/FIRST_SNAPSHOT_29173_32172.md)

## Findings through Phase 33172

At the same 50 ps endpoints, fine sampling exposed returns in 667 of 945 retained water observations, compared with 216 on the coarse grid. The frozen neighbor clue met the forecast and ranking criteria in two of four independently started simulations. [Results and limits](notes/MATCHED_WATER_32173_33172.md)

## Phases 36173–46172

In 360 paired tastings, adding two blood-oxygen measures reduced held-out error in predicting within-person saltiness differences from 1.110 to 1.097 points. The uncertainty interval included zero. Transferring the fitted signal terms to an odor task increased error for both soups. Individual oral sodium activity and the origin of a point of view remain unmeasured. [Report and uncertainty](notes/TASTE_SIGNAL_36173_46172.md)

## Phases 50201–55200

In four repeated recipes, adding the remembered sweet finish of the original tasting changed held-out Brier error for a remembered salty beginning on the repeat from 0.07414 to 0.07313. The 95% interval for the gain included zero in both directions. The workbook records sensory reports and leaves same-trial oral delivery and neural activity unmeasured. [Forecasts, uncertainty and pilot implication](results/taste_branches/direction/README.md)

## Phases 55201–55204

In one panel of 68 people, using three prior ratings reduced held-out fourth-rating error compared with two. The fourth differed in 44 of 58 person–dose combinations with matching first ratings. In four simulated NaCl solutions, 352 of 591 equal-count windows ended with different water identities. In 132 of the 239 identical-set windows an original water was outside at an intermediate snapshot. These results support testing repeat schedules and recording molecular identities over time. A link between these measurements and subjective experience remains untested. [Taste](results/taste_branches/reference_ratings/README.md) · [Hydration](results/bridge_water/shell_identity/README.md) · [Reproduce](reproducibility/repeats_and_shells/README.md)

## Phases 55205–60204

Naming a simple salt sample tracked a stronger early-salt contrast in retrospective reports from 29 people. Two live panels gave uncertain estimates, and naming salt added little to forecasts for an unseen person. A separate 68-person threshold task did not show a clear association with adjacent-dose ordering. [Phases 55,205–60,204 · Can naming salt alone predict what someone reports in a mixture?](results/taste_branches/recognition/README.md)

## Phases 60205–65204

Among the same 49 people, 27 named a salty beginning for S13 versus 18 for S12. The salt total matched while the salt schedule, acid and lemon changed. Every one of the ten eligible recipe pairs changed other channels. Missing crossed recipes prevent a salt-only interpretation. [Report, unusual combinations and tested mathematical bound](results/taste_branches/redistribution/README.md)

## Phases 65205–70204

The assistant followed 12/12 side switches. Copying its first answers recovered 0/12 switches and reading the darker circle center recovered 12/12. Five thousand finite-model calculations identify which records separate two proposed ways to produce answers. This measures input tracking and leaves subjective experience unresolved. [Changed-card experiment and model grid](results/assistant_comparison/report_replay/README.md)

## Phases 70205–75204

The assistant gave the designated search location on 96 of 96 named questions, including 48 answers on name-swapped stories where witnesses disagreed. A last-observation-per-person program also scored 96. In the finite observer model, two attendance questions could jointly settle agreement even when either alone left the odds unchanged. The behavioral task tests tracking named histories. [Study, limits and 5,000 results](results/assistant_comparison/witness_history/README.md)

## Phases 75205–80204

The session scored 128/128 named search answers following explicit testimony rules. It followed four trusted current messages even when they contradicted both the last direct sighting and the true location. A two-condition program matched every answer. The grid separates predicting a search from finding the token. [Report, source and checks](results/assistant_comparison/testimony/README.md)

## Phases 80205–85204

In 78 people's archived ratings, a ten-point change toward consensus was 5.64 percentage points more frequent with independent sources (paired 95% interval 2.14–9.15). A source-aware program and the assistant both solved 48/48 fictional items. Shared errors can produce apparent corroboration even when witnesses observe separately. The evidence measures belief change and conditional inference. The mechanism of subjective experience remains open. [Data, limits and proposed intervention](results/assistant_comparison/source_origins/README.md)

## Phases 85205–90204

Both an original-record lookup and the assistant recovered both endpoints on 32/32 episodes while the original board remained available. Two competing programs with identical ordinary answers gave different recollections after a controlled working-log edit. A blinded observer's information determines which distinctions it can detect. Subjective experience remains unmeasured. [Study and controls](results/assistant_comparison/event_memory/README.md)

### Retained-state pilot following phase 90,204

A decoder received an eight-number state and a new routing rule after a small recurrent network saw an event. Swapping that state with the one from the opposite event reversed both answers on all 576 matched cases for each of three training seeds. Restoring the same state preserved both answers. A blank state gave 50% accuracy. This validates a controlled test of functional retention in the purpose-trained networks. [Protocol, observations and reproduction](results/assistant_comparison/retained_state_pilot/README.md)

## Masked-face EEG with and without a face report

In a secondary analysis of public recordings, the early visual signal distinguished easier from harder masking in both tasks. At 250–290 ms, the mean shift was −2.88 µV during ring detection and −0.28 µV during face reporting in the later 25 participants. An N2 template learned from face-report trials correctly ordered 10/25 held-out ring-task participants. Single-trial face experience during ring detection remains unknown. [Results, source checks and code](results/eeg_no_report/README.md)

## Phases 90205–95204

In the public S12 and S13 comparison, 2 of 49 recall panelists gave opposite nonzero salt-label directions for the beginning and finish. The same total can make a beginning and the integrated remainder mathematically interchangeable as clues. A shortened trial tests discrimination before any ending is available. No new sensory experiment has been conducted. [Paired counts, missing information and pilot options](results/taste_branches/endings/README.md)

## Phases 95205–105204

A strong-start rule and a weak-finish rule make identical predictions on the matched-total mirror pair in a worked model. They differ on matched-start and matched-finish control pairs. The correction preserves the original primary outcome, labels the extra comparisons as unequal in total salt, and adds explicit delivery, missing-answer and participant-level checks. All results in this batch are computational. [Revised proposal](reproducibility/taste_correction/PILOT.md) · [Results and limits](results/taste_branches/correction/README.md)

## Phases 105205–205204

A live-label comparison never reversed in the tested timing and occupancy definitions, though it tied in 38 of 100 settings in the check-all panel. Recipe differences remain confounded. The spherical forecast had mixed results across the two panels. A balanced pulse sequence can reset a single modeled filter and can overshoot when mistuned. The first request for a lab is a delivery check. [Findings, counterexamples and limitations](results/taste_branches/stress/README.md)

## Phases 205205–305204

[Ion gradients, chemical work, timing, scalp patterns, dream reports and memory](results/ion_trigger/README.md) · [Methods, counting correction and verification](reproducibility/ion_trigger/README.md) · [First page](phases/205205-206204.md)

The 100,000 parameterized comparisons reuse human EEG data and illustrative models. Matched voltage can conceal different transport work. An early signal ordered two physical conditions across tasks. Neither scalp forecast improved the primary experience-report comparison in either cohort. The role of fields in conscious experience is unresolved.

## Phases 305205–405204

[Dream awareness, voluntary influence and recall](results/dream_control/README.md) · [First 1,000 questions](phases/305205-306204.md) · [Methods and count bound](reproducibility/dream_control/README.md) · [Proposed comparison](reproducibility/dream_control/TEST.md)

The 100,000 parameterized questions reuse published summaries and previously archived report codes. An exploratory calculation on ten frequent lucid dreamers bounds how many rated planning higher awake and intention enactment higher during lucid dreaming. No layer count or consciousness threshold has been established.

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
