# Find a phase in the paired tasting study

Each row answers one question about a fixed soup formulation and a change in the same person’s rating. The full ledger contains reference and fitted errors, the number of people in each held-out group and the difference for all four checks. Positive gain means the fitted prediction had lower mean squared error. The four signs follow fold order. For the rotation question, the reference is the mean error when the signal is reassigned to the other two cues. For the other four questions, the reference uses only cue, order and prior exposure.

[Research report](../../notes/TASTE_SIGNAL_36173_46172.md) · [All fold-level scores](phases.tsv.gz) · [Primary endpoint](summary.json) · [Second experiment](transfer.json) · [Eight project questions for any phase](../../reproducibility/taste_signal/phase.py)

| Recipe | Phase range, 500 rows per page |
|---|---|
| Reduced-salt egg | [36,173–36,672](browse/36173-36672.tsv) · [36,673–37,172](browse/36673-37172.tsv) · [37,173–37,672](browse/37173-37672.tsv) · [37,673–38,172](browse/37673-38172.tsv) · [38,173–38,672](browse/38173-38672.tsv) |
| Regular egg | [38,673–39,172](browse/38673-39172.tsv) · [39,173–39,672](browse/39173-39672.tsv) · [39,673–40,172](browse/39673-40172.tsv) · [40,173–40,672](browse/40173-40672.tsv) · [40,673–41,172](browse/40673-41172.tsv) |
| Reduced-salt corn | [41,173–41,672](browse/41173-41672.tsv) · [41,673–42,172](browse/41673-42172.tsv) · [42,173–42,672](browse/42173-42672.tsv) · [42,673–43,172](browse/42673-43172.tsv) · [43,173–43,672](browse/43173-43672.tsv) |
| Regular corn | [43,673–44,172](browse/43673-44172.tsv) · [44,173–44,672](browse/44173-44672.tsv) · [44,673–45,172](browse/44673-45172.tsv) · [45,173–45,672](browse/45173-45672.tsv) · [45,673–46,172](browse/45673-46172.tsv) |

For example, Phase 41,183 evaluates the primary two-signal model for reduced-salt corn; Phase 41,187 tests the same fit under within-person signal reassignment. Phase 46,172 scores a spatial difference on the palatability outcome. Each five-row group is one question tree. The grid revisits the same people, tastings, cues and channels throughout.
