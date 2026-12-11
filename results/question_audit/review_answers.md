# Answers to the seven public review requests

Each numbered entry preserves a listed request from the issue. Overlapping requests are kept because their scope differs. “Answered” includes a documented method when the request asks for a method. “Partial” identifies a remaining part of the request. The issue tracker state is separate from this evidence assessment.

## [Issue 1](https://github.com/DioExodus99/unbounded-aspect-dynamics/issues/1)

**1.1 · Partial.** Are the finite-size, geometric, instrumental, or environmental assumptions appropriate for a movable-source gradiometer? Where could the point-source simplification fail?

A spherical, spherically symmetric mass acts like a point at exterior locations. Actual density asymmetry, support masses, position error and finite sensor extent require an apparatus-specific model. [Evidence](../../notes/PHASE_43_CONTROLLED_GRAVITY_FEASIBILITY.md)

**1.2 · Partial.** What specific systematic effects dominate a sub-0.23 µGal combined-uncertainty target in such a geometry?

Source-position accuracy, geometry, calibration and environmental gradients enter the budget. Ranking them at 0.23 µGal requires surveyed positions, calibration and noise records for the instrument. [Evidence](../../notes/PHASE_43_CONTROLLED_GRAVITY_FEASIBILITY.md)

**1.3 · Open.** Is there a public, ethically shareable raw gradiometer dataset with characterized source-mass position changes suitable for verifying the analysis pipeline?

Published moving-mass atom experiments exist. I found public differential-interferometer records, but could not verify a suitable public raw series with measured mass positions and timing for this exact pipeline. [Evidence](https://doi.org/10.5281/zenodo.15166669)

**1.4 · Answered.** Does the inclusion of a spacetime metric and stress-energy block in UAD do anything beyond repackaging well-established GR? (Our working conclusion: no.)

The currently specified block reproduces standard weak-field gravity. It adds no independently testable prediction in the worked apparatus. [Evidence](../../notes/PHASE_43_CONTROLLED_GRAVITY_FEASIBILITY.md)

**1.5 · Open.** What physically motivated, measurable deviation could be proposed that respects energy-momentum conservation and differs from conventional predictions? Unsupported consciousness-to-gravity assumptions are out of scope.

UAD specifies no separate conservation-consistent departure with a numerical prediction in that apparatus. An explicit alternative equation and its observable residual are still needed. [Evidence](../../notes/PHASE_42_REALITY_WARPING_COMPATIBILITY.md)

## [Issue 2](https://github.com/DioExodus99/unbounded-aspect-dynamics/issues/2)

**2.1 · Answered.** How should prestimulus alpha phase be estimated without poststimulus filter leakage and without assigning phases to recordings without a genuine oscillatory component?

Use past-only estimation with a prespecified reference time. Fit the estimator in development data, test it with a known-phase synthetic signal, and qualify oscillatory power, signal-to-noise and phase error before interpreting a trial. Withhold a phase when it is unidentifiable. [Evidence](https://doi.org/10.1016/j.neuroimage.2020.116761)

**2.2 · Answered.** Which EEG phase-coupling methods (e.g., wPLI, debiased wPLI, imaginary coherence, source reconstruction) provide the most credible checks against common reference, volume conduction, and sample-size bias?

Use debiased squared wPLI and imaginary coherency as complementary lag-sensitive checks, equalize trial counts and repeat across references or source-space choices. Instantaneous common sources and sensitivity to genuine zero-lag activity limit interpretation. The estimators alone do not establish a causal connection. [Evidence](https://doi.org/10.1016/j.neuroimage.2011.01.055)

**2.3 · Answered.** What published participant-level seen/unseen EEG recordings with valid stimulus times and behavioral labels would permit independent, participant-held-out replication, preferably with attention/no-report controls?

OpenNeuro ds006171 supplies timing, cue tasks, catch trials and visibility labels. The independently collected ds005273 supplies a second masked-detection study. Split by person and verify labels separately in each archive. [Evidence](../../notes/KINETICS_VISIBILITY_16159_17158.md)

**2.4 · Partial.** What selective intervention can distinguish phase-associated changes in perceptual reporting from changes in task performance, sensory threshold, motor readiness, or memory?

A randomized phase-targeted versus yoked-timing design can test reports while recording target discrimination, catches, motor choices, alpha power and trial history. Selective causal action has not been demonstrated in UAD. [Evidence](../../notes/PHASE_45_CAUSAL_PHASE_IDENTIFIABILITY.md)

**2.5 · Answered.** What would convincingly falsify a proposed phase-based component of UAD, even if it predicted reported perception in some datasets?

For a necessity claim, a qualified conscious-perception case lacking the feature is a counterexample. For a sufficiency claim, an appropriate negative case with the same feature challenges it. For predictive advantage, freeze the feature and comparator and test across held-out people and tasks. A null in one task addresses that scope only. [Evidence](../../notes/PHASE_44_PHASING_AND_CONSCIOUSNESS.md)

## [Issue 3](https://github.com/DioExodus99/unbounded-aspect-dynamics/issues/3)

**3.1 · Partial.** What physically feasible stimulation or recording design might selectively test phase's influence while checking changes to power, baseline excitability, fatigue and attention?

A closed-loop cue or stimulus timed to two well-estimated phases, plus sham/yoked and amplitude-matched trials, is a candidate design. Device delays, adequate randomization and control of excitability need bench and human validation. [Evidence](../../notes/PHASE_45_CAUSAL_PHASE_IDENTIFIABILITY.md)

**3.2 · Answered.** How should phase be estimated with strictly pre-event samples and a verified oscillatory component, without bidirectional-filter leakage or arbitrary phase reference?

Estimate only from a window ending before the measured display event, report the polarity and phase reference, and validate error near the window edge at qualified oscillatory amplitudes. There is a development implementation and a published estimator comparison. [Evidence](https://doi.org/10.1016/j.neuroimage.2020.116761)

**3.3 · Answered.** What strong conventional full-history predictors and artifact controls should be included to avoid overstating a compact UAD representation?

Give both models identical pre-event samples, bandwidth, trial labels and subject splits. Include power, contrast, attention, trial order, eye activity and a regularized lagged-waveform model. Select regularization only within training people and check post-event leakage by construction. [Evidence](../../notes/PHASE_48_DEVELOPMENT_ALPHA.md)

**3.4 · Answered.** Are there independent public recordings with no-report or objective-discrimination controls that could distinguish reporting changes from sensory encoding?

Cohen and colleagues report public raw and processed EEG for masked faces under report and no-report instructions. Their behavioral control and masking design can test report dependence. A private experience label for every no-report trial is unavailable. [Evidence](https://osf.io/6d5av/)

## [Issue 4](https://github.com/DioExodus99/unbounded-aspect-dynamics/issues/4)

**4.1 · Partial.** Is the candidate raw response mapping (124=seen, 125=unseen) authoritative when derived 'subjective_r' is missing, and what exclusion/synchronization rules are required?

Source code specifies 124 as seen and 125 as unseen. In 7,929 explicitly labeled noninformative-cue trials every marker agreed. Missing labels still need unique trial matches, ordering and timing checks; ambiguous records remain unscored. [Evidence](../../notes/KINETICS_VISIBILITY_16159_17158.md)

**4.2 · Answered.** Is there an authoritative task-specific event codebook for 101–114 and 98/99, with exact cue validity and Gabor orientation/location encoding?

In the noninformative task, 101/102 are left cue, left target, vertical/horizontal. 111/112 are left cue, right target. 103/104 are right cue, left target. 113/114 are right cue, right target. 98 and 99 are left- and right-cued catches. Each cue side has 45 in each of its four target cells and 20 catches. [Evidence](https://github.com/necog-UAM/PrestimAlphaPhase/blob/bc363da9a495670f627322f13a5a1a1ef6ce1363/task/aleatorization_alpha.m#L185-L197)

**4.3 · Partial.** When should photodiode marker 128 replace recorded stimulus onset, and were any BIDS timestamps already corrected?

The development pipeline anchors to a verified code-128 photodiode edge after the target trigger, within 100 ms, and checks digital sample alignment. Applying an additional delay to an already corrected timestamp could double-count it. A file-by-file conversion history is missing. [Evidence](../../notes/PHASE_48_WAVEFORM_FEASIBILITY.md)

**4.4 · Answered.** What event-recovery protocol would avoid leaking response information into prestimulus EEG features?

Resolve labels from same-trial markers in a separate step. Extract features from pre-event EEG only, anchored to the verified photodiode. Lock inclusion and timing before unmasking outcomes. Phase 48 implemented an approximately −800 to −100 ms feature window. [Evidence](../../notes/PHASE_48_DEVELOPMENT_ALPHA.md)

**4.5 · Open.** Do any of these missingness patterns relate to task exclusions, technical recording issues, or intended preprocessing in Melcón et al. (2024)?

A response being absent from a derived field is observable. The reason the exporter omitted it has not been established. Original conversion logs or a verified reproduction of the conversion are needed. [Evidence](../../notes/PHASE_46_EVENT_LABEL_RECOVERY_AND_SDT_READINESS.md)

**4.6 · Partial.** Is there a recommended way to reconstruct integer BDF sample indices from `onset` seconds and photodiode marker 128, with the appropriate sample-zero and hardware-delay conventions? The current UAD analysis refuses to infer physical alpha phase until this timing is checked.

For the checked BDF files, decode the event sample as one-based, verify the raw Status edge and agreement with rounded onset within one sample, and anchor the feature to the verified photodiode. A universal conversion or hardware-delay rule for all tasks has not been established. [Evidence](../../notes/PHASE_48_DEVELOPMENT_ALPHA.md)

## [Issue 5](https://github.com/DioExodus99/unbounded-aspect-dynamics/issues/5)

**5.1 · Partial.** Is the 124/125 response-marker mapping sufficient to reconstruct a trial outcome after verifying event order and photodiode timing? What additional information from the original code is essential?

The marker is sufficient for a recorded button meaning in the checked mapping. Recover an outcome only with one response on the same trial, ordered events, counterbalanced mapping implemented by the task, and explicit eligibility rules. Unmatched rows still lack a uniquely recoverable report. [Evidence](../../notes/KINETICS_VISIBILITY_16159_17158.md)

**5.2 · Open.** Could a single missing raw response event interrupt export synchronization for later derived labels in this BIDS conversion, or is there a different documented explanation?

A lost event is a possible synchronization failure. The observed pattern does not identify the cause in the BIDS converter. A replay of the original raw-to-derived export with versioned code and logs is needed. [Evidence](../../notes/PHASE_46_EVENT_LABEL_RECOVERY_AND_SDT_READINESS.md)

**5.3 · Partial.** What is the authoritative mapping of the composite cue-task stimulus/catch event codes and the applicable exclusion criteria?

Composite stimulus and catch codes are established for the noninformative task. The complete study-wide exclusion and synchronization rules for every task and participant still require provenance. [Evidence](../../notes/KINETICS_VISIBILITY_16159_17158.md)

**5.4 · Open.** Can an independent team reproduce the counts from a complete local BIDS download and source-code provenance?

UAD checked the counts internally. I found no documented independent team reproducing the full BIDS download and exclusions. The public sources and scripts make that check possible. [Evidence](../../notes/PHASE_46_CROSS_AUDIT_RECONCILIATION.md)

## [Issue 6](https://github.com/DioExodus99/unbounded-aspect-dynamics/issues/6)

**6.1 · Partial.** Is the 124=seen,125=unseen trial-number reconstruction valid through the dataset's entire recorded task stream? How should code 128 photodiode corrections, mixed sample values, and noninformative task codes 98/99 be handled?

The no-cue audit recovered 3,610 of 3,629 missing derived responses under its matching rule. Nineteen stayed ambiguous. The noninformative cue codebook is established, and raw alignment is checked only where the edge and timing tests pass. [Evidence](../../notes/PHASE_46_EVENT_LABEL_RECOVERY_AND_SDT_READINESS.md)

**6.2 · Answered.** What analysis would most convincingly distinguish phase-dependent sensory gain/noise reduction from altered criterion, as explored in Pilipenko, McGowan & Samaha (2026), given the phase-null findings of Melcón et al. (2024)?

Use a participant-grouped detection model with both catches and targets. Shared phase terms measure changes in response tendency, and phase-by-target terms test differential detection under the model. Account for contrast and power, and report hits, false alarms and discrimination. Separating gain from internal noise needs additional assumptions or manipulations. [Evidence](../../notes/PHASE_48_DEVELOPMENT_ALPHA.md)

**6.3 · Partial.** Can the source of noncausal filtering leakage be eliminated with a strictly pre-onset alpha-phase estimator and a fair, comparably expressive full-history EEG comparator?

Past-only extraction removes access to future samples. The development fixed 10 Hz term gave no mean improvement over the power/task baseline. An equally informed and comparably expressive, independently validated full-history comparison remains outstanding. [Evidence](../../notes/PHASE_48_DEVELOPMENT_ALPHA.md)

**6.4 · Partial.** Which preexisting public EEG waveform dataset (including true catch trials, visibility and discrimination reports) supports replication with separated attention and contrast controls?

OpenNeuro ds006171 includes cue tasks, catch trials, objective and subjective responses and target contrast. Adaptive contrast and study design complicate the separation of attention and contrast. A replication must show adequate matched cells or manipulate them independently. [Evidence](../../notes/PHASE_47_SIGNAL_DETECTION_AND_NEURAL_MECHANISMS.md)

**6.5 · Open.** What physically feasible, ethically approved experiment could selectively intervene on phase without merely changing power, fatigue, or attention?

A selective UAD phase intervention with documented ethics approval, hardware validation, sham and adequate power/attention controls has not been identified. The current design and prior recordings cannot establish selectivity. [Evidence](../../notes/PHASE_45_CAUSAL_PHASE_IDENTIFIABILITY.md)

## [Issue 7](https://github.com/DioExodus99/unbounded-aspect-dynamics/issues/7)

**7.1 · Answered.** What distance or minimum time outside would you use to distinguish a sustained departure from a brief recrossing, and what published definition would you compare against?

For this analysis use the existing 0.32 nm shell and a primary sampled outside span of at least 2 ps. Compare any crossing and spans of 0.5, 1 and 5 ps. Impey, Madden and McDonald provide the historical residence-time reference. Here 208 of 945 retained observations met the 2 ps rule. [Evidence](water_duration.tsv)

**7.2 · Answered.** With four independent starts and many overlapping windows per start, which uncertainty summary would you trust?

Give each independent start equal weight. Show all four fractions and each leave-one-start-out mean. The fine-minus-coarse gain averaged 46.81 percentage points across starts and ranged from 41.60 to 50.89 points on leaving one out. The range is a sensitivity summary. [Evidence](water_start_means.tsv)

**7.3 · Open.** Is there a public bulk NaCl trajectory with stable water identities, a different water or ion model, and sufficiently fine time spacing for a transfer check? A DOI and the frame interval are enough.

I found archives of bulk electrolyte inputs and trajectories with a membrane or surface. I could not verify a released alternative-model bulk NaCl trajectory with persistent water IDs and a sufficiently fine frame interval. The four UAD runs use one force field. [Evidence](../../notes/MATCHED_WATER_32173_33172.md)

For the water residence definition see [Impey, Madden and McDonald](https://doi.org/10.1021/j150643a008). For the EEG no-report data see the [authors’ data-sharing statement](https://www.michaelacohen.net/uploads/5/9/0/7/59073133/cohencerebcortex2024.pdf#page=2).
