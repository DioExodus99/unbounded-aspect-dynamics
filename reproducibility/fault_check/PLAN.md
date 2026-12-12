# Can a warning tell us when to stop correcting?

UAD 6,005,205 through 36,005,204. Internal design plan fixed before the scored run. The earlier [orientation study](../../results/orientation/README.md) found that every improvement over a separate reference disappeared when the shared fault vanished. This study asks whether a flag that observes the fault itself can prevent that reversal. Earlier results and previously archived EEG summaries were known. Timing runs used disjoint counters and no scoring. None count as phases.

## Unit

Use 10 possible pairs among target, three local references and a separate reference. Use five paired flip rates and ten pre-fault sign accuracies per channel, exactly as in the prior study. Cross those five million configurations with six monitor settings. A phase is one complete simulation protocol with 5,000 cases per hypothetical label in each of ten conditions and eight scoring methods using the same cases. This gives 30 million settings, 100,000 cases per phase and three trillion cases overall. These are related variants in one model. No artificial label comes from a person.

The initial five observations are the signed target and signed references in the orientation model. We preserve the three local references' agreement pattern under common reversal and the separate vote (target times fourth reference). Add a binary flag of the paired error, conditionally independent of the initial signs given the error event. The flag receives no truth label. For simulation, sample the 16-cell joint distribution of local pattern, flag and correctness of the separate vote. Only pattern and flag decide whether to keep or invert that vote. Direct observation of experience, report reliability and any physical implementation of this flag remain open.

## Fixed conditions

The reference case uses a shared flip of the selected pair with probability d = 1/16 to 5/16. Test flag sensitivities and false-positive probabilities (1/2, 0), (3/4, 0), (15/16, 0), (3/4, 1/64), (3/4, 1/16) and (3/4, 3/16). A zero false-positive setting is an idealized limit.

Test the nominal rule unchanged in ten settings, in order. Use original, no paired event, one eighth of the original event rate, no event with false-positive probability up by 1/16, sensitivity halved, an uninformative flag with the same nominal marginal frequency, a uniform choice among the other nine pairs on each event, original event rate with false positives up by 1/16, total reversal of the separate vote, and a negative control that randomizes the separate vote's correctness given each observed pattern and flag. No selecting or dropping stress conditions after seeing results.

## Rules and decisions

Use separate vote alone, pattern alone (the earlier symmetric rule), flag alone by likelihood, always reversing on an alarm for pairs affecting the separate vote, conditional-independence likelihood combining pattern and flag given correctness, full joint square-root profile (check equality with ordinary likelihood), guarded inversion and agreement. Guarded inversion changes a vote only when flagged and the flip is favored both nominally and under a joint stress of one-eighth rate, half sensitivity and 1/16 extra false positives. Agreement defers unless nominal and guarded decisions agree. Split exact ties evenly in scoring. In cells impossible under training use the separate vote as a fixed fallback and report that convention. Report coverage.

The primary endpoint is improvement in expected nominal accuracy of joint over pattern, with no sacrifice against separate when the event is absent. Require at least one percentage point gain over both pattern and separate in the reference case, at least 90% nominal coverage, and no loss versus separate in either no-event or rare-event conditions. Report whether these same designs still meet the no-loss requirement when false alarms rise in the absence of the fault. Separate the clean-flag and imperfect-flag results. Also test guarded inversion against the same requirements. Compare nominal, minimum and mean over the nine non-null conditions. Report wins, ties, losses, chart round trip and numerical errors. Explain why any gain did or did not occur. Do not count an abstention as a positive detection.

Enumerate all cell probabilities independently of random scoring. Flag sampled null deviations over three points. Stop interpretation for a pooled null departure over 0.1 percentage point or an unresolved verification failure. Compare full output digests on repeat runs, vector and scalar counts, and independent replays across all blocks. Preserve ordered compact primary scores and deterministic readers. Use the first design per pair and rate block, the last phase and the 10, 20 and 30 million milestones as fixed examples.

## Human boundary check

Use the same condition-average EEG data as the last release. Can disagreement among three amplitude features predict an error by the N2 spatial template? Use only the initial 15 people to train signs, map and flagging rule. Estimate training errors by leave-one-out within those 15. Flag local patterns with a strict majority of spatial errors, with no alert for unseen patterns or ties. Test on the other 25 people in each task, both across and within tasks. Count true and false alerts and errors missed. Evaluate the separate rule, inversion and abstention at a warning. This is a retrospective reanalysis of an exploratory rule already seen. Physical delay is independently known. No simulation result can serve as a calibration for conscious experience.

## Workload accounting

Measure throughput of the sampler separately from exact scoring, verification and publication. Do not infer subscription cost, remaining credits or a maximum system capacity from timings. Aggregate identical records for evaluating all eight rules. Record phases as completed only after the full checks pass.
