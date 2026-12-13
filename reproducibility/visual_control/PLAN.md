# Can two control tasks separate an apparent taste shift from choosing the cued side?

Local advance analysis plan, December 2026, prepared before this grid was scored. The concurrent picture and a cue-copying rule could produce identical reports. We compare two additional responses from separate trials in an artificial model. There is no known ground truth for how a person actually experienced salt. All settings are thought experiments.

## Design

One case pairs a late-cue localization report with an uncued comparison response after a concurrent cue. Score each as 1 if the chosen location is on the side that was cued, 0 otherwise. A participant responding to an uncued comparison would have seen a cue on the original target presentation. Imagine counterbalancing the order of the two comparison samples and decoding the answer back into a side. At the laboratory the two tasks should occur in distinct randomized blocks. These binary choices simplify what may really be centered, diffuse or uncertain perceptions.

Two candidate generators are S, sensory displacement with possible memory effects, and B, biased report with possible transfer to matching. The labels describe assumptions. In each environment balance hidden generator, left/right visual cue c=−1 or +1, whether a weak physical offset agrees with the cue x=−1 or +1, and independent vs common response noise. Use 832 indexed cases per stratum, giving 106,496 cases per phase. A shared threshold represents an extreme dependence challenge. The same data are scored by every rule.

Let the eight decimal digits d0 to d7 of the setting range from 0 to 9. Set physical sensitivity h=8+4d0, j=8+4d1, late cue terms P=4d2, Q=8+4d3, matching terms M=8+4d4, N=4d5, side biases b=2d6−9 and f=2d7−9. The late and matching thresholds are 128+xh+cb+P and 128+xj+cf+M for S. Replace P,M with Q,N for B. All thresholds count outcomes in 256. Do not estimate human prevalence with the proportion of settings in this artificial grid.

1. Weak physical offset and the nominal terms above. Use exact equal-prior likelihoods, pooling the two noise conditions. Freeze the joint classifier and both single-response classifiers separately for each combination of c and x. These classifiers have oracle knowledge of the nominal response tables. They do not constitute a fitted human test.
2. Centered taste with x set to zero. Retain the assigned x for the original classifier. It now acts as a balanced arbitrary reference direction.
3. Halve the four cue terms. This simulates attenuation across sessions.
4. Increase P and N by 12 and decrease Q and M by 8. This erodes the intended specificity of each control and can reverse it.
5. Equalize the two mechanisms to the arithmetic mean of their late terms and the mean of their matching terms. This is an indistinguishable alternative even with both tasks.
6. Remove all cue terms. Retain side bias.
7. Exchange S and B. All unlabeled observation frequencies remain exactly as in the nominal mixture.
8. Replace both reports with the same concurrent-cue map task. Use physical sensitivity h, side bias b and a cue term of 32 for both reports and generators. Answering toward the seen cue is then perfectly compatible with both causes.

## Screens and limits

A tie is an abstention scored at half credit. Require at least 55% exact balanced accuracy with 50% or higher coverage in settings 1–3 and no worse than chance in 4. Repeat on independent samples from the same laws. Count the successes also beating both single tasks by one percentage point in each of 1–3. Check the subset where the late cue favors B (Q>P) and matching favors S (M>N). Break down independent and shared-noise cases. Verify chance in 5, 6, 8 and the exact mirror in 7. Check both the UAD inverse stereographic likelihood representation and ordinary probabilities, retaining all original terms. Any differences in their classifications, mirror failures or pooled null departures of more than 0.1 percentage point require investigation before interpretation.

This is one distinct research question with 100,000,000 parameterized experiments. Use IDs 1052093594–1152093593 only after the preceding recovery grid is verified. Keep this ledger separate. Compare independent replays of endpoints and internal IDs to the compiled counts. A simulated success asks whether the control assumptions can be tested on reference stimuli. A failure or an unknown assumption stops the corresponding human inference. No independent evidence about consciousness is supplied by these artificial cases.
