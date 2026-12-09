# Reproduce phases 19173–20172

Run from the repository root with Python 3.10 or newer. The batch uses the standard library. The published case ledger supports offline replay.

```sh
python reproducibility/distinct_questions/run.py --phase 19298
python reproducibility/distinct_questions/run.py --output /tmp/uad-replay
python reproducibility/distinct_questions/verify.py --output /tmp/uad-replay
python reproducibility/distinct_questions/verify.py --cells-only --phase 19298
```

The first command selects and scores only one question. The last command needs only the fixed question catalog and the compressed cell table. To rebuild all cases and thresholds directly from upstream sources, give the runner a separate cache directory. It reads the six prior result tables and one input manifest from this checkout, obtains any missing informative-cue event sheets at the pinned OpenNeuro revision and verifies their SHA-256 hashes. An already populated cache works offline. Verify the rebuilt directory with the same independent verifier.

```sh
python reproducibility/distinct_questions/run.py --source-cache /tmp/uad-openneuro --output /tmp/uad-rebuilt
python reproducibility/distinct_questions/verify.py --output /tmp/uad-rebuilt
diff -r results/distinct_questions /tmp/uad-rebuilt
```

To launch each of the 1,000 phases as its own process and verify each individual card, run `python reproducibility/distinct_questions/verify_individual.py`.

Exact compressed file bytes can depend on the Python/zlib version. The numerical checks use exact integer comparisons where possible and floating-point tolerances for forecasts. Archives use fixed timestamps. [Frozen protocol](PROTOCOL.md) · [Preregistered questions](registered_questions.tsv) · [Research report](../../notes/DISTINCT_QUESTIONS_19173_20172.md)

## Inputs and case keys

| Domain | Case unit and key | Data provenance |
| --- | --- | --- |
| Salt-water contact | An eligible sodium checkpoint, keyed by prior phase number. Threshold 3.48 Å. The alternative endpoint requires contact with some other chloride and none with the named partner during the two following snapshots. | [Source](../../results/focal_view/phases.tsv) · [Method](../focal_view/PROTOCOL.md) |
| Water cones | Sodium ID/frame, cutoff 3.2 Å, chloride-facing 60° cone. Replacement is the smaller of the numbers entering and leaving. Retention counts shared water oxygen IDs. | [Source](../../results/ion_shape/cases.tsv.gz) · [Method](../ion_shape/shape.py) |
| Rotary pump | Selected checkpoint in one of two molecular simulation runs, identified by prior phase number. The fraction is smoothed, $q=(W+0.5)/(W+P+1)$. Positive rotation is over the preceding three ns. | [Source](../../results/pump_state/phases.tsv) · [Qualifying loss and return definitions](../pump_state/PROTOCOL.md) |
| Human vision | Observer/trial, informative task. Codes 12 and 22 are horizontal targets. Signed contrast is used as recorded. Trials share people. The unused 25–36 group remains reserved. | [23 source-file hashes](../../results/focal_view/public_inputs.tsv) · [OpenNeuro source revision](https://github.com/OpenNeuroDatasets/ds006171/tree/6e95574c171bed376b9e1c0c1507a7bd556a787c) |
| Dream reports | Study/episode, one eight-second setting. Labels 0, 1 and 2 distinguish no reported experience, an impression without recalled content, and recalled content. Subjects contribute repeated observations. | [Source](../../results/dream_probe/features.tsv.gz) · [Study contexts](../../notes/DREAM_PROBE_14159_15158.md) |
| Ion-pair lifetimes | One known-parameter simulation fit, identified by prior phase number. An unresolved spherical fit and an ordinary lifetime within a factor of two are distinct outputs. Strong masking and biased equilibrium input are separate simulation conditions and never co-occur. | [Source](../../results/pair_lifetime/phases.tsv) · [Physical assumptions](../../notes/ION_PAIR_LIFETIMES_15159_16158.md) |
| Membranes | Graph/profile/potassium/coupling/gap at dt 0.01 with matched stimulation and sham. Receiver index 7. | [Source](../../results/ion_action/membrane.tsv) · [Implementation](../ion_action/membrane.cpp) |
| Circle | Hexadecimal mask of a nonempty subset of 12 directions. Rotations share one representative. Each marked direction permits replies within a closed ±60° arc on the continuous circle. | [Enumeration](panels.py) · [Continuous-angle cross-check](verify.py) |
| Machines | Nine digits for actions A and B and the three allowed-answer masks. State labels are exchangeable and action names fixed. Mask 1 allows zero, 2 allows one and 3 allows either. | [Backward reachability](panels.py) · [Forward exploration](verify.py) |
| Fault-tolerant questions | Hex mask of selected probes about count 0–7. A marked erasure identifies which answer is missing. One incorrect answer can occur at an unknown index. The replacement endpoint means zero versus any positive count. | [Distance tests](panels.py) · [Explicit corruption checks](verify.py) |

The first two panels share a salt-water simulation. The contract uses the named calibration and evaluation splits, not independent replication at every checkpoint. The visual-trial, water-exchange and retrospective motor-rotation readings can incorporate current measurements. Ground-truth parameters in simulated spectra have no automatic measured counterpart in an experiment.

## Output fields and verification

The case ledger stores a case identifier, split, five bits in catalog clue order and two bits in catalog target order. The compressed table keeps case count and both event counts per occupied clue pattern and split. The column audit uses zero-based indices 0–4 for clues and 5–6 for endpoints. The sole identical-or-complementary pair in a full panel was machine clue 4 and endpoint 0. No two clue columns within a domain coincided or were complements over the full panel. No two outcome columns within a domain coincided or were complements. The 13 individually decoded probes are also distinct.

Each output line records the original question and tested indices, the decision, its numerical score if supported, the support and the evidence. For rates, joint enrichment and sign reversal, support is the smallest required cell size. For necessary and sufficient conditions it is the number of applicable cases. For midpoint comparisons it is the smallest used calibration level count. For resolution it is the number of eligible mixed parent groups. When an implication fails, the witness identifies an exception. When it holds, a witness is an applicable example and the full count establishes the archive result.

The verifier scores each hypothesis twice, directly from cases and from grouped counts. It checks the preregistration, card text and perspectives, uniqueness, witnesses, decision/support/score, summary tables and output file hashes. It independently covers all 4,095 nonempty circle configurations under rotation, all 19,683 labeled machines under state renaming, and all 8,191 nonempty probe panels using explicit erasures and possible flipped answers. The scores for printed cases and full rebuild commands can be checked separately. [Case-level results](../../results/distinct_questions/tests.tsv) · [All scores from compressed counts](verify.py)
