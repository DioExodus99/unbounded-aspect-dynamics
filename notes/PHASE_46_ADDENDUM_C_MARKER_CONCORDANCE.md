# Phase 46 Addendum C — Cross-field response-marker agreement check

**Date:** December 6, 2026. **Classification:** Post hoc diagnostic, motivated by response-trigger presence discovered in Addendum B. Do not amend the previously frozen primary results.

## Hypothesis to check

According to the provided public BIDS codebook for ds006171, a raw event trigger of 124 indicates reported-seen and 125 indicates reported-unseen. When trial_number has an unambiguous stimulus/catch code **and** a valid subjective_r field (0 or 1), do those two response records agree?

Run this check on the **24 development subjects only**, the 'nocue' task only, counting:
1. trials with valid subjective_r and exactly one response trigger code 124 or 125;
2. matching and mismatching pairs (124 vs field 1; 125 vs field 0);
3. trials with a valid field but no response trigger or both markers;
4. trials missing subjective_r but having exactly one raw response trigger, both markers, or neither;
5. IDs of any exceptional/mismatched trials, for technical debugging, without participant identifiers beyond dataset subject codes.

Treat this as source-field reliability, not independent human experimental replication. **Do not change the primary Phase 46 counts or backfill subjective_r labels** without a separately marked sensitivity analysis and independent author/codebook review. Sub-25..36 remain untouched. No EEG waveforms, neural phase, or phenomenal awareness measured.