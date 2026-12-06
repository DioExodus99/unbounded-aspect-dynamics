# UAD Phase 45 — Causal identifiability of neural phase and conscious-perception reports

**Prepared:** December 6, 2026  
**Status:** exact synthetic causal counterexamples; newly inspected *public dataset metadata* for ds006171; literature triangulation; a prospective analysis plan. **No participant EEG waveforms analyzed, no new intervention, no phenomenal-consciousness measure, and no new physical law.**

## 1. Why this study follows Phase 44

Phase 44 showed that brain-wave phase and synchrony can be represented in the UAD framework without turning them into a consciousness detector. The deeper question is now **mechanism**, not merely correlation: if a phase feature predicts an individual's reported awareness, *what actually produces that relationship?*

Existing evidence is mixed, and several findings concern **visual performance**, not the intrinsic existence of subjective experience:

- Mathewson et al. (2009) reported an association between pre-stimulus alpha phase and near-threshold visual detection.
- Melcón et al. (2024) examined three attention-cue conditions, found an association with pre-stimulus alpha **amplitude**, and reported no significant phase effect, with moderate Bayesian evidence for a phase null under their study conditions.
- A 2024 double-blind, sham-controlled study reported that phase-shifted tACS modified alpha traveling-wave patterns and visual contrast detection thresholds, contingent on fatigue. This manipulation may affect multiple neural properties.
- Jaegle & Ro (2014) reported phase-dependent perception changes after rhythmic parietal TMS, but a neural stimulation outcome does not, by itself, identify a unique mediator of phenomenal consciousness.
- A later sham-controlled tACS study reported some enhancement of pre-stimulus alpha power without corresponding improvements in visual contrast detection.

These are neither mutually identical tasks nor evidence of a settled causal mechanism. UAD must be capable of explaining both positive and null results without post-hoc parameter changes.

## 2. Exact counterexample A: same data, different causes

Let P be a binary, operational **phase-state proxy** (not a literal measurement of all neural phase), and Y a binary *report that a target was seen*. Consider two structural causal models.

**Model A — phase-proxy state directly determines report propensity:**
- P ~ Bernoulli(0.5).
- P(Y=1 | P=1) = 0.8, P(Y=1 | P=0) = 0.2.
- Hypothetical selective do(P=1) would give P(Y=1)=0.8; do(P=0) would give 0.2.

**Model B — a hidden common cause:**
- U ~ Bernoulli(0.5); P = U.
- P(Y=1 | U=1)=0.8; P(Y=1 | U=0)=0.2.
- Phase proxy P does not directly cause Y; hypothetical do(P=1) or do(P=0) leaves P(Y=1)=0.5.

Both models have exactly the same passive observational distribution:

| P | Y=0 | Y=1 |
|---:|---:|---:|
| 0 | 0.40 | 0.10 |
| 1 | 0.10 | 0.40 |

A phase-based classifier achieves **80% optimal accuracy** in either model for equally likely classes. No amount of observational data about P and Y alone can distinguish these two stipulated causal mechanisms. This is an **exact mathematical counterexample**, not a measured EEG result.

The hypothetical do(P) refers to manipulation of the underlying modeled state, **not software editing a sensor channel**. Feasibility and selective manipulation of neuronal phase must be established separately.

## 3. Exact counterexample B: randomized stimulation is not automatically phase-specific

Let Z be randomized sham/stimulation assignment. Suppose a chosen intervention causes measured phase proxy P=Z **and** alpha-power proxy A=Z. Let the report probability be 0.2 for Z=0 and 0.8 for Z=1.

Two distinct explanations yield **the identical complete observed joint distribution of (Z,P,A,Y)**:

- **Phase-mediation hypothesis:** Y responds to P; A merely co-changes.
- **Power-mediation hypothesis:** Y responds to A; P merely co-changes.

The randomized intention-to-treat effect on Y is 0.6 in both. Yet a genuinely selective manipulation of P *holding A fixed* predicts a 0.6 report-probability difference in the first model and **zero** in the second.

Therefore, even a well-randomized, sham-controlled manipulation that simultaneously changes phase and power **does not identify the phase-specific mediated effect** without additional independent variation, assumptions and checks. The constructed perfect co-change is deliberately extreme: it is a counterexample to automatic inference, not a description of actual tACS biology.

## 4. Exact counterexample C: post-stimulus signal masquerading as a prestimulus predictor

Construct 100 balanced synthetic trials, with identical raw samples at all times t<0. At post-event samples t=0 and t=1, the simulated signal equals +1 for a seen label and -1 for unseen.

At time t=-1, a **noncausal symmetric five-sample moving-average feature** uses samples t=-3,-2,-1,0,1 and returns +0.4 for seen, -0.4 for unseen. A threshold classifier now reaches **100% accuracy**, even though the true prestimulus samples contained **zero information** about Y.

A strictly past-only five-sample feature at t=-1 uses -5,-4,-3,-2,-1 and yields exactly zero for both labels: **50% accuracy** on the balanced constructed set.

This is a generic filter-leakage demonstration rather than a complete phase-estimation pipeline. **Offline zero-phase and bidirectional filters can also use future observations**. A valid prestimulus phase study must prevent post-event information from entering phase extraction, referencing, interpolation, artifact rejection and model selection.

## 5. An actual human-EEG dataset suitable for challenging Phase 45

We inspected **metadata only**, not trial outcomes or EEG sample values, from:

- OpenNeuro **ds006171**, mirrored by [NEMAR on006171](https://nemar.org/dataset/on006171), DOI: 10.18112/openneuro.ds006171.v1.0.0.
- Public GitHub source: https://github.com/nemarDatasets/on006171
- 36 subject directories verified on the public repository; three tasks: 'nocue', 'noninformative' (50% cue validity), 'informative' (100%).
- The inspected 'sub-01' EEG sidecar indicates **1024 Hz**, **128 EEG channels** and **4 EOG channels** (and other recorded channels).
- Trial-event documentation encodes four present Gabor location/orientation conditions (11,12,21,22), absent catch trials (31,32), subjective response 0=unseen or 1=seen, and trial-specific Gabor contrast.
- Event code **128** identifies a photodiode marker used for screen-delay correction; the dataset documentation says to align subsequent trigger codes appropriately rather than taking stimulus onsets naively.
- Verified existing posterior channel names in the public channel sidecar: O1, Oz, O2, POz, PPO1, PPOz, PPO2.
- Metadata provenance: dataset_description.json blob SHA 'af8a3f8bdd1574d03c60d05765bb50e23458582b'; sub-01 nocue event definitions SHA '9f0c684dff79c6cc2013b630e8c4e1fd616bd7'; EEG recording JSON SHA available from the public repo; channel table SHA '05d34dfed607e3831a9adffd4474f885ce9d2898'.

The published paper behind this dataset has **already reported a phase-null finding**, and its broad result informed our research question. Therefore, any future reanalysis of this dataset is **post-publication and exploratory**, not a genuinely blinded preregistered independent confirmation—even if we keep specific participants' trial outcomes untouched for internal testing.

**No actual EEG samples have been read:** outbound data networking was unavailable in this execution environment. The 36 accessible subject directories do not independently guarantee all 36 continuous recordings can be downloaded or used.

## 6. Phase 45 exploratory EEG analysis rules — specified before opening trial outcomes

These are a **new phase-specific exploration plan**, not a retroactive amendment to the frozen Phase 40–41 protocol for ds005273.

1. **Internal split by fixed IDs:** subjects 01–24 for modeling/QC; subjects 25–36 reserved for a single held-out evaluation. Report failed downloads and unusable recordings transparently. Do not silently replace participants after looking at report labels.
2. **Outcome:** among physically present Gabor trials, Y=1 for reported seen, Y=0 for reported unseen; exclude trials with missing or ambiguous subjective responses according to a frozen codebook. Analyze absent catch trials separately as false-alarm/signal-detection controls. Use objective orientation-report subset only as an exploratory external indicator, not as a substitute for experience.
3. **Stimulus alignment:** use the documented photodiode marker and verify trial number, Gabor position, orientation and trial-specific contrast; measure clock timing error. Do not treat every event as a stimulus onset.
4. **Prestimulus feature:** plan an 8–12 Hz alpha estimator using **only samples before each corrected stimulus onset**, with one-sided temporal filtering, finite-length/edge tests and a fixed analysis time of -50 ms. Record estimator latency, phase convention and whether a genuine oscillatory alpha component is present. If the recorded interval is too short to yield a stable estimate, report the analysis as infeasible rather than adding poststimulus samples.
5. **Single primary sensor:** Oz, present in the inspected sidecar. Additional channels O1,O2,POz,PPO1,PPOz,PPO2 are **exploratory**, with multiplicity correction; do not select the best sensor from held-out data.
6. **Models:** M0 = participant/task effects or train-only normalization, trial-specific contrast, target side/orientation, cue condition, trial index, alpha power, EOG/artifact and baseline nuisance terms. M1 = M0 plus sin(phi) and cos(phi) of Oz phase. M2 = fair regularized conventional **full prestimulus EEG-history** model with at least the same information, capacity checked by nested train-only selection. UAD phase summaries cannot contain more information than the complete history from which they are derived.
7. **Primary metric:** participant-average held-out binary log loss, contrasting M0 vs M1. Use a within-development cross-validation for tuning and participant-cluster bootstrap with transparent uncertainty. Only a stable improvement surviving appropriate controls would warrant independent replication; it would **not establish phase causality or subjective experience**.
8. **Confound and falsification tests:** examine the no-cue task first, then test cue-condition interactions; compare phase against power, contrast, false alarms, trial-order drift, response bias and latency. Include phase-shuffled, time-reversed and deliberately acausal-filtered negative-control pipelines; the acausal pipeline is *diagnostic only* and must never define the main result. Monitor poor-alpha and artifact-exclusion rates by report label.
9. **Causal follow-up (future, not performed):** independently approved and sham-controlled stimulation in a research laboratory with direct assessment of both phase **and power** changes, plus sensory stimulation artifacts and feasible checks of mediator selectivity. A randomized treatment effect is not automatically a phase-specific effect.
10. **No claiming consciousness explained:** better report decoding is a behavioral-neural finding, not a measurement or proof of intrinsic phenomenal experience (\(\chi_?\)).

## 7. UAD representation and limits

Phase 44 introduced optional measurable phase descriptors. Phase 45 extends its verification record with a causal-identifiability audit:

\[
\Xi^{\langle V\rangle}_{45}=
\langle X,\mathcal P,H,M,N,E,K,Q_{\rm optional},
\Phi_{\rm EEG},A_{\alpha},Z,R,\chi_?;\mathcal I\rangle,
\]

where \(A_\alpha\) is the measured alpha-amplitude/power descriptor, Z a **specified** intervention assignment when one exists, and \(\mathcal I\) a log of assumptions, confounders, instrumental checks and which causal effects are **identified** rather than merely inferred. In passive EEG studies there is no randomized Z; do **not** fabricate one.

The notation is standard structured mathematics and confers **no new causal identifiability**. It is helpful only if it forces missing assumptions and invalid explanations to be documented and challenged.

## 8. Reproducibility, falsification, and status

- [Exact Python toy test](../reproducibility/phase45_causal_phase_identifiability.py) — standard library, fractions, assertions. Executed locally; all checks passed.
- [Saved toy outputs](../results/phase45_identifiability_results.json) — explicitly marked synthetic.
- **Falsification target:** any evidence of genuine direct phase influence must survive a fair nuisance/alpha-power/full-history comparison and a feasible *selective* intervention; otherwise describe it as prediction, not identified cause.
- **Remaining blocker:** actual EEG waveforms; original and replication data cannot be inferred from filenames or published aggregates.

## Sources

1. Melcón et al., *Psychophysiology* (2024). No prestimulus alpha phase effect under three cueing paradigms. https://doi.org/10.1111/psyp.14525
2. Melcón et al. (2026), NEMAR public ds006171 release. https://nemar.org/dataset/on006171
3. Mathewson et al., *J Neurosci* (2009), prestimulus alpha phase and visual awareness. https://doi.org/10.1523/JNEUROSCI.3963-08.2009
4. State-dependent alpha traveling wave tACS, *J Neurosci* (2024). https://doi.org/10.1523/JNEUROSCI.2023-23.2024
5. Jaegle & Ro, *Journal of Cognitive Neuroscience* (2014). DOI https://doi.org/10.1162/jocn_a_00494
6. Prestimulus alpha power enhancement via tACS does not influence visual contrast detection, PMID 41511279. https://pubmed.ncbi.nlm.nih.gov/41511279/
7. NEMAR official dataset information and BIDS event codebook: https://github.com/nemarDatasets/on006171
8. Phase 44 UAD report: [Phasing and consciousness](PHASE_44_PHASING_AND_CONSCIOUSNESS.md).

**No author, recipient, or existing laboratory has endorsed this work. AI assisted the synthesis and toy-model code.**
