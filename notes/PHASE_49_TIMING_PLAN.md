# Phase 49 — Development timing sensitivity plan

Question: did requiring the optional TSV sample field to agree with the EEG clock select a subset of trials that materially changes the Phase 48 result?

Use only ds006171 sub-01–24 no-cue. Retain strict Phase 48 event matches. For each remaining row, search ±1 sample around the rounded TSV onset for exactly one transition into its stated low-byte trigger code. Accept it only if its edge is assigned to exactly one TSV row and it preserves chronological order. Do not infer missing outcomes or modify response labels. Reuse the Phase 48 photodiode/response, artifact, contrast, window, estimator, model and participant-fold rules. Run the strict comparator on the same local input bytes and require identical feature rows to those used for Phase 48.

Report rescued event rows, recovered eligible trials, and changes in the three paired predictive gains. The primary comparison is the phase-by-target interaction gain over the shared-phase model. A positive gain favors adding the sensitivity terms. Use equal participant weights and descriptive paired participant bootstrap intervals. A stable sign alone cannot establish equivalence. Inspect any unmatched or ambiguous rows; do not further tune matching based on predictive performance. This development robustness check leaves sub-25–36 unopened.
