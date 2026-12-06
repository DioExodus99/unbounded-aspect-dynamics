# UAD Phase 46 — Real experimental event integrity and awareness–attention confounding

**Date:** 2026-12-06  
**Status:** Original exploratory quality-control reanalysis of public **human experiment event metadata**, not EEG waveform analysis. No human EEG electrical samples were fetched; no brain-phase effect, awareness mechanism, causal intervention, or novel law was measured.

## Question

Can we use OpenNeuro **ds006171** / NEMAR **on006171** to compare conscious visual-detection reports under no cue, noninformative cue, and informative cue conditions without relying on potentially missing or mismatched outcome labels?

This is the follow-on to [Phase 45](PHASE_45_CAUSAL_PHASE_IDENTIFIABILITY.md), which showed that a phase/report correlation cannot by itself identify a phase-specific causal mechanism.

## Source and scope

- Original study: Melcón et al., *Psychophysiology* **61** (2024), e14525, [DOI 10.1111/psyp.14525](https://doi.org/10.1111/psyp.14525).
- Public dataset: [NEMAR on006171](https://nemar.org/dataset/on006171), [OpenNeuro ds006171](https://openneuro.org/datasets/ds006171); NEMAR v1.0.0.
- Original published conclusion: pre-stimulus alpha **amplitude** predicted visual detection in particular conditions, whereas robust alpha **phase** effects were not supported; the authors reported moderate Bayesian evidence for absence of phase effects under their experimental conditions. **UAD has not overturned this result.**
- Analysis explicitly restricted to **sub-01 through sub-24**, the exploratory *development* participants assigned in Phase 45. **No data or outcomes were opened from the reserved subjects 25–36.**
- Three possible tasks per subject: nocue, noninformative (50% spatial cue validity), informative (100% validity).
- Raw EEG files are much larger than the event files and were **not accessed**. All findings below are about publicly released TSV event records, not electrophysiology.
- Source Git blob SHAs of each checked TSV are in [summary JSON](../results/phase46_development_qc_summary.json) and six per-batch files.

## Method and important codebook caveat

The public BIDS TSV fields include 'onset', 'trial_type', 'trial_number', 'gabor_contrast', and 'subjective_r'. We extracted one candidate target row per trial by checking for **finite trial-specific Gabor contrast** (stimulus present) or a documented/observed catch marker (31,32,98,99). We did **not** count cue markers (1,2), question/answer markers, or photodiode events (128) as Gabor stimuli.

The no-cue/informative conditions mainly use Gabor codes 11,12,21,22 and absent 31,32. However, noninformative trials use stimulus codes including **101,102,103,104,111,112,113,114** and catch codes **98,99**. The generic events JSON lists the shorter 11,12,21,22,31,32 code family, so this discrepancy requires verification from the original authors. We selected stimulus-present events by a *nonmissing contrast* rather than assuming a cross-task universal event code.

The TSV also contains raw **124** (reported seen) and **125** (reported unseen) answer triggers. We checked them **only** when there was exactly one such marker with the same trial number. These are *potential* independent checks on 'subjective_r', **not automatically substituted labels**. Confirm the correspondence with author documentation and optical event timing before imputing.

Photodiode marker 128 often occurs approximately 39 ms after the nominal target event. We paired the first 128 marker within 200 ms *following the candidate target event*, in the same trial, without interpreting this as an already corrected EEG epoch time. The event timestamp 'onset' is not necessarily the physical display onset. The photodiode marker also occurs with cue events, which must not be confused with target timing.

## Development data audit — empirical counts

| Measure | Verified public event-log count |
|---|---:|
| Possible participant×task event files | 72 |
| Event files found | **70** |
| Files absent in this mirror | sub-01/informative; sub-02/noninformative |
| Candidate trials | **27,989** |
| Stimulus-present trials | **25,190** |
| Stimulus-absent catch trials | **2,799** |
| Present-stimulus trials with a visible 0/1 'subjective_r' | **21,561** |
| Present-stimulus trials **without** a derived 0/1 'subjective_r' | **3,629 (14.41%)** |
| Missing derived labels with one matching 124/125 response trigger | **3,610** |
| Mismatches between populated 'subjective_r' and the matching single raw 124/125 trigger | **0** |
| Candidate stimulus events followed by a photodiode marker in same trial | **27,989** |

There is **no claim that 3,610 trials have been definitively repaired**. The raw triggers are a strong provenance lead needing confirmation of timestamp alignment and response mapping. There are 19 missing-derived-label trials lacking exactly one compatible response trigger under this simple matching algorithm. The audit also recorded 22 trials without exactly one raw response marker across all event types.

### Variation across cue conditions

| Condition | Accessible event files | Present trials | Missing derived outcome labels | Fraction missing | Seen among *labeled* |
|---|---:|---:|---:|---:|---:|
| No cue | 24 | 8,636 | 1,848 | **21.40%** | 47.39% |
| Noninformative cue | 23 | 8,278 | 1,144 | **13.82%** | 47.20% |
| Informative cue | 23 | 8,276 | 637 | **7.70%** | 49.17% |

The observed report percentages above are **selected complete-case descriptive proportions**, not an estimate of the causal effect of cueing, nor a prediction of subjective consciousness. Missingness is concentrated in particular subject/task records, so condition comparisons can be biased.

For example:
- **sub-03/noninformative**: 354/360 stimulus-present 'subjective_r' values missing; 353 have a single raw response trigger candidate.
- **sub-16/nocue**: 329/360 derived values missing; 328 candidates.
- **sub-16/noninformative**: 326/360 missing; 323 candidates.
- **sub-04/informative**: 251/360 missing; 250 candidates.
- Twelve additional development recordings with missing-label counts are documented in the machine-readable audit.

## Missing-label sensitivity: not a confidence interval

With **10,340** known reported-seen trials and **11,221** known reported-unseen trials out of 25,190 stimulus-present trials:

- Complete-case seen fraction: **10,340/21,561 = 47.96%**.
- If all 3,629 missing values were unseen, the population of these recorded trials would have seen fraction **41.05%**.
- If all were seen, it would be **55.45%**.

Thus **the logical missing-data uncertainty spans 41.05%–55.45%** without an assumption about the missing outcomes. These are worst-case arithmetic bounds, **not** statistical confidence limits or estimates of plausible values. Per-task bounds are:

| Condition | Worst-case seen-rate interval |
|---|---:|
| No cue | 37.25%–58.65% |
| Noninformative | 40.67%–54.49% |
| Informative | 45.38%–53.08% |

The ranges overlap substantially. This does **not** imply missingness is random, that any condition effect is absent, or that either the raw marker candidates or the missing derived fields are wrong. It demonstrates why analyses must specify missing-data and response-validation rules in advance.

## Additional spot-check: the BIDS sample-index field

After the aggregate audit, we inspected the **literal sample-column representations** in four specific *development* event TSV files. The BIDS task-events specification describes the optional `sample` column as an **integer** sample index. In the publicly served TSV text, some entries instead appear as Unicode glyphs or other nonnumeric strings.

| Development event file | Nonnumeric sample values | Total event rows |
|---|---:|---:|
| sub-01 / nocue | **75** | 1,253 |
| sub-03 / noninformative | **81** | 2,044 |
| sub-04 / informative | **77** | 2,056 |
| sub-16 / nocue | **76** | 1,255 |

That's **309 nonnumeric representations among 6,608 inspected event rows** across these four files. The inspection is a *four-file spot-check*, not a full 70-file estimate. Example displayed tokens include `ጪ`, `ᒃ`, `ⴀ`, and `᜜`.

**Interpretation caution:** this establishes only that the public `sample` text cannot uniformly be parsed as an integer in those files. It could reflect the metadata export/rendering path, not an error in the underlying experiment or continuous BDF recordings. The separate `onset`-seconds column remains numeric in inspected examples, but its precision and alignment to BDF samples, response markers, and code-128 photodiode edges need independent validation. Do **not** silently cast, interpolate, or substitute timestamps and then interpret alpha *phase*, which is highly time-sensitive.

- [Four-file raw-TSV spot-check and source blob hashes](../results/phase46_sample_index_spotcheck.json)
- [BIDS v1.8.0 task events specification](https://bids-specification.readthedocs.io/en/v1.8.0/04-modality-specific-files/05-task-events.html)

## What this changes in our next test

1. **Stop before neural phase fitting:** ask dataset authors for task-specific trigger codebook, any known issues with the derived 'subjective_r' column, and precise photo/response synchronization.
2. **Protect the Phase 45 held-out group:** subjects 25–36 remain unopened; this is an exploratory inspection of only 01–24.
3. **Version all label repairs:** if a repair protocol is confirmed, preserve both the original TSV's fields and a derived, separately named response variable with explicit provenance. Do not overwrite source data or silently reassign labels.
4. **Never use future samples to infer prestimulus alpha phase.** Any phase estimator must be causal/edge-aware, with placebo and leakage controls, as detailed in Phase 45.
5. **Report signal detection controls:** present-trial hit rates and absent-trial false alarm rates must be analyzed with contrast, trial order, response bias and cue validity; simple observed overall hit rates are not a neural-consciousness metric.
6. **Keep full-history baselines:** a phase feature extracted from the same EEG history cannot surpass it in ideal information content; finite-sample efficiency is a different question.
7. **Use actual waveforms when obtainable:** the present audit contains no EEG voltages and cannot test alpha phase or power. A real electrophysiological prediction should be labeled exploratory on this already-published dataset.

## Reproducibility and independent checking

- [Standard-library Python event auditor](../reproducibility/phase46_event_qc.py): reads development event TSV files, groups markers by 'trial_number', checks the response codebook and photodiode pairing, aggregates counts. It has a synthetic parser self-test.
- [Aggregated 70-file QC with source Git blob IDs](../results/phase46_development_qc_summary.json).
- [Mathematical missing-label bounds](../results/phase46_missingness_sensitivity.json).
- Per-file source/count records: [01–04](../results/phase46_development_qc_01_04.json), [05–08](../results/phase46_development_qc_05_08.json), [09–12](../results/phase46_development_qc_09_12.json), [13–16](../results/phase46_development_qc_13_16.json), [17–20](../results/phase46_development_qc_17_20.json), [21–24](../results/phase46_development_qc_21_24.json).
- Commands (run locally with internet or downloaded metadata): 'python reproducibility/phase46_event_qc.py --self-test' and 'python reproducibility/phase46_event_qc.py --from-github --output phase46_qc.json'.
- No raw, identifiable, participant-level biomedical data are copied into this repository. Released aggregates are from a public CC0 dataset.

### What UAD gains

Phase 46 does **not** improve or validate the mathematical UAD consciousness hypothesis. It provides **a real-world falsification safeguard:** measured perceptual reports are not reliable model labels unless the data-generation and synchronization process is checked. Source, derived observation, and unmeasured phenomenal aspect must remain distinct in the UAD verification record.

**Factual status:** new public-event metadata audit performed, procedural shortcomings identified, results published for external review, waveforms and causal mechanisms still untested. Independent author feedback is pending; do not infer agreement.

## References

1. Melcón et al. (2024), DOI [10.1111/psyp.14525](https://doi.org/10.1111/psyp.14525).
2. Public dataset [NEMAR on006171](https://nemar.org/dataset/on006171), CC0, version 1.0.0; [OpenNeuro ds006171](https://openneuro.org/datasets/ds006171).
3. Public BIDS mirror/source and event JSON [nemarDatasets/on006171](https://github.com/nemarDatasets/on006171).
4. Phase 45 UAD [causal-phase identifiability](PHASE_45_CAUSAL_PHASE_IDENTIFIABILITY.md).

**Research assembled and audited with AI assistance. No new experimental human/animal study was performed, and the project is not independently peer reviewed.**
