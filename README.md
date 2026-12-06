# Unbounded Aspect Dynamics (UAD)

**Open research archive and reproducibility workspace — version 0.1 (December 2026)**

> **Research status:** exploratory, primarily mathematical and computational, **not peer reviewed**. We have **not** discovered a validated consciousness detector, a novel law of physics, or a new fundamental branch of mathematics. No biological mechanism of phenomenal consciousness has been established. The reports and scripts include **successful tests, failed ideas, and counterexamples**.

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
| Human participant EEG **waveform** analysis by UAD | **Not yet completed** |
| Molecular–neural causal intervention experiment or new human experiment | **Not performed** |
| Independently validated consciousness theory or novel mathematics | **Not established** |

The Phase 41 metadata audit found 8,294 stimulus-present trials labeled reported-seen or reported-unseen across 22 accessible development event records, with 739 experimental trials lacking one of the response labels accepted by the original authors' preprocessing script. These are *quality-control observations*, not neural results. The absence of the requested EEG waveforms means **there is currently no observed UAD-vs-baseline EEG prediction score**.

## Critical test

Use real existing EEG and predeclared participant-level splits to compare:

1. Stimulus, behavioral and present-state baseline;
2. Conventional models with equivalent temporal information (including adequate full-history models);
3. Compact UAD-inspired temporal and causal descriptors;
4. Time-shuffled, reversed, label-shuffled, artifact and negative controls.

Evaluate generalization on participants held out during model design, calibration and threshold selection, using the **same information access** and comparable model complexity. Differences in reports can be affected by attention, confidence, motor behavior or memory. Neural correlations or computational information measures do **not** establish subjective consciousness or physical causation.

A candidate feature is rejected or narrowed if it fails strong conventional models and preregistered controls. Details in [`protocols/PHASE_40_PROTOCOL.md`](protocols/PHASE_40_PROTOCOL.md), [`notes/PHASE_41_RESEARCH_REPORT.md`](notes/PHASE_41_RESEARCH_REPORT.md) and [`RESEARCH_STATUS.md`](RESEARCH_STATUS.md).

## Data and independent research

- EEG dataset: *Neural representation of consciously seen and unseen information*, OpenNeuro `ds005273`; [NEMAR mirror](https://nemar.org/dataset/on005273), DOI `10.82901/nemar.on005273`; originally released under CC0. **Raw participant EEG waveforms are not included here.**
- COGITATE: preregistered adversarial comparisons of consciousness theories. We cite the study as an independent reference, **not** evidence validating UAD.
- Previous study reports cite published neuroscience; those sources are distinct from our synthetic experiments and have not all been independently reanalyzed.

## Repository layout

| Location | Contents |
|---|---|
| [`protocols/`](protocols/) | Frozen pilot analysis protocol and data-access notes |
| [`notes/`](notes/) | Original editable phase reports, methodologies and negative results |
| [`reports/`](reports/) | Original PDF reports, retained for provenance |
| [`studies/`](studies/) | Extracted code, CSV, JSON and documentation grouped by original ZIP package; **no compatibility guarantee across phases** |
| [`historical_packages/`](historical_packages/) | Preserved original research ZIPs without rewriting prior claims |
| [`provenance/`](provenance/) | SHA-256 checksums, recovered-phase index and provenance limitations |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | How researchers can provide falsifications, replication and data contributions |

## Open technical questions for independent reviewers

- Can a direction-sensitive feature add out-of-sample information beyond **full** conventional state-history models, without information leakage?
- Which perception and no-report controls can separate awareness from stimulus strength, attention, confidence and reporting?
- Does a temporal marker generalize across laboratories, participants, sleep, anesthesia, and recording modalities?
- Which interventions would identify **causal necessity** of any candidate mechanism rather than correlations caused by common inputs?
- Does this physical model predict any experimentally distinguishable result related to conscious experience, or does it merely re-encode existing dynamics?

We welcome detailed criticism and counterexamples via GitHub issues. Do not upload identifiable participant data, private lab files, or unpublished collaborators' work without permission.

## Attribution, licensing and transparency

Research assembled and coordinated by **Joe Lewis**, with substantial AI assistance in mathematical model generation, experimental-code drafting and literature synthesis. Independent verification remains essential. Individual scripts and reports retain their original provenance. **No license granting broad reuse has yet been chosen**; see [`LICENSE_NOTICE.md`](LICENSE_NOTICE.md). Repository publication does not imply endorsement by any researcher contacted by email.