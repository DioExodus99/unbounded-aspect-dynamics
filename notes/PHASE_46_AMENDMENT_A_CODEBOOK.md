# Phase 46 — Transparent amendment A: incomplete task-event codebook

**Date:** December 6, 2026. **Reason:** Schema inconsistency discovered upon first inspection of development subject sub-01 event rows, after commit of the initial Phase 46 audit protocol. This is a documented amendment, **not** a correction made in response to the outcomes or calculated contrasts.

## Newly discovered source issue

- The public BIDS event JSON for 'nocue' lists present-stimulus event codes 11,12,21,22 and catch codes 31,32.
- In subject sub-01's 'noninformative' task, the actual `trial_type` field contains examples **103, 112, 114** on Gabor presentations. The adjacent public JSON copy lists 11,12,21,22 but does not explain those composite codes. A sample of 'informative' recordings can be missing for some subjects.
- The event TSV has a `sample` column that is not reliably represented as numeric ASCII in the GitHub text fetch. We will **not** use this field for behavioral auditing or infer EEG timing from it.
- The dataset's published abstract describes three cueing conditions. There is no justifiable reason to assume the no-cue label mapping applies to the cued recordings without the author-supplied trigger dictionary.

## Revised executable scope — audit only the 'nocue' condition

Proceed using the originally prespecified event rules **only for 'nocue' TSV files from development subjects sub-01 through sub-24**. Other task files may be listed for **availability metadata only** (no behavioral outcome rows processed). Maintain the original held-out sub-25 through sub-36 untouched.

The original cross-condition comparison is **paused**, not silently reclassified as unsuccessful or dropped because of its results. It requires an independently verified codebook for 'noninformative' and 'informative' events before any statistical interpretation. A future implementation will be marked **Phase 46 amendment B** with provenance.

No changes to the already frozen response, contrast, missingness, tie or reporting rules for no-cue trials. This remains an exploratory dataset-specific **behavioral event audit**, not analysis of neural phase or experience.

Sources: [initial Phase 46 protocol](PHASE_46_PREDECLARED_EVENT_AUDIT.md); [NEMAR on006171](https://nemar.org/dataset/on006171); [BIDS mirror](https://github.com/nemarDatasets/on006171).

**Evidence classification:** verified raw-event schema mismatch; interpretation of composite codes remains unknown pending source verification.

[Phase 46 amendment B](KINETICS_VISIBILITY_16159_17158.md) now resolves the noninformative cue codes from the authors’ public task scripts and audits the corresponding event tables.
