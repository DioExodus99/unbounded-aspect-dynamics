# Masked checks on two rotary pump trajectories

This is a retrospective audit. The upstream documentation, examples and reported count of interruptions are already known. The check masks columns for exact reconstruction. There is no fresh validation cohort.

## Measurements

The stored DNE unit vector (x,y,z) encodes a = x/(1−z), the angle for the neighborhood of the tracked sodium, and b = y/(1−z), a scaled rotor increment. Let W and P be counts of nearby water and protein oxygen atoms. The repository uses sin²(a) = (W + 1/2)/(W + P + 1).

At each checkpoint hide W, P, the source angle and all timing labels. Recover the set of possible (W,P) by searching nonnegative integer counts. Sweep a total-count ceiling of 8, 12, 16 or 24. Use 12 for the main example. These are sensitivity assumptions. Do not treat 12 as a known physical bound. Allow 1e−9 for rounding the inferred fraction. Also check added absolute error tolerances 0.01 and 0.05 in that fraction. Compare with observing W+P as one extra scalar under the same ceiling. Score empty sets, exact recovery of P, membership of the held-out truth, ambiguity of P=0, and the worst width of P among compatible values. Report set membership separately from singleton counts.

## Time

Treat the inventory as a binary series of logged sustained interruptions, not raw contact. Reconstruct the inventory flags on integer times from 0 through the last sampled time. Hide all samples except fixed strides of 2, 5 or 10 ns and both endpoints. Try all stride offsets. At each mask, compute the exact possible number of interruption onsets with and without the event definition that each recorded gap lasts at least three samples, keeping the last gap open when appropriate. Verify that each interval contains the complete inventory count. Bound only discrete inventory entries. The inventory cannot exclude shorter zero-contact spells or events between raw samples.
