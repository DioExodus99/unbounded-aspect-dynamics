# Can a missing answer fool us about control?

**Yes, in this model.** Imagine trying to turn a cup blue without changing a yellow book beside it. A researcher gets no answer. Did you miss the instruction? Did both objects change? Did you lose the scene, forget it, or have trouble answering? A blank does not distinguish those possibilities. Even a long series of blanks can support the wrong explanation if we misunderstand who can answer.

[Read a worked experiment](../../phases/595205-605204.md) · [Download the offline explorer](https://raw.githubusercontent.com/DioExodus99/unbounded-aspect-dynamics/main/results/control_design/Explorer.html) · [All phase ranges](../../phases/README.md) · [Math, code and checks](../../reproducibility/control_design/README.md)

## What changed in this release

Phases **405,205–905,204** use a larger unit. One phase is a complete simulated experiment with a reference observation, four manipulations, six scoring rules and ten conditions. Each condition has 5,000 five-observation cases for each of two rival causes. That makes 100,000 cases per phase and 50 billion overall. The earlier 100,000-phase release contained 100,000 parameterized questions. The units differ. We matched the numerical scale in cases per experiment. We did not repeat that entire literature review or create 100,000 distinct hypotheses inside each phase.

The 500,000 experiments vary the pair of causes, information recorded and four manipulations. They share **50 families and one illustrative model**. The many combinations test sensitivity to those choices. They supply no independent subjects or biological observations. The settings have no calibrated frequency in the world.

## The result worth keeping

We extended the sphere representation to track **whether an answer arrived** separately from **what the answer said**. First we used both sources of information. Then we kept the scoring rule fixed and swapped how often the two simulated causes produced an answer. This did not alter what either cause would say when an answer arrived.

![Comparison of stable and reversed rates in 200,000 simulations](reversal.png)

In all **200,000** designs with a reporting problem as one possible cause, counting availability helped the sphere rule in the original setting and hurt it after reversal. Averaging over every possible five-observation sequence, accuracy went from **91.06% to 26.39%**. The sphere rule based on answer content alone went from **72.09% to 71.73%**. Being far below chance means the rule systematically favored the wrong cause. In the **300,000** other designs the two rates were already equal within each observation. Swapping them changed nothing in expectation. There, both rules averaged about 75.03%.

There is a simple reason for the collapse. If an absent answer usually points toward B, a rule can learn to call blanks B. When the collection process changes so blanks mostly come from A, the rule keeps calling them B. Repeating the same comparison only makes that mistake easier to measure.

## Did sphere math improve?

It gained a useful diagnostic. The new score did **not** earn a general recommendation. The table uses simulated accuracy percentages across all 500,000 designs. The nine-condition mean includes the original and eight stress tests. The worst column averages each design's lowest accuracy over those nine conditions. The null is separate.

| Rule | Original | Reversed | Mean of nine | Mean worst | Null |
|---|---:|---:|---:|---:|---:|
| Ordinary squared error | 81.34 | 54.63 | 74.35 | 49.28 | 50.00 |
| Sphere using answer content | 73.85 | 73.71 | 71.79 | 66.06 | 50.00 |
| Sphere with half weight on each version | 80.70 | 62.30 | 75.22 | 57.09 | 50.00 |
| Sphere including availability | 81.44 | 55.57 | 74.61 | 50.36 | 50.00 |
| Ordinary full likelihood | 81.92 | 55.78 | 75.06 | 50.69 | 50.00 |
| Likelihood using answer content | 74.53 | 73.97 | 72.30 | 66.72 | 50.00 |

The [advance plan](../../reproducibility/control_design/PLAN.md) required at least a one-point improvement on both original and worst accuracy, measured against **each** of the content sphere and ordinary squared error. The joint sphere cleared the first benchmark in one design, the second in 1,283 and both in **zero**. The half-weight rule also cleared both in zero. The highest nine-condition mean came from half weighting. The highest average worst performance came from conditional likelihood. The nine settings receive equal weight by design. Neither ranking tells us how common a failure is in people.

**An additional mathematical result.** If the response pattern is equally likely to have its original or reversed direction for a whole case and the content model stays fixed, the likelihood of the pattern of blanks cancels from the choice between causes. Ordinary conditional likelihood is then optimal under equal class probabilities and equal mistake costs. We derived this after the first run and checked it by summing the probabilities of 2,819,400,000 design-specific outcome sequences across all designs. It is a conditional result, with no implication that real missing data should always be ignored. [Derivation and limits](../../reproducibility/control_design/README.md#what-cancels-when-direction-is-unknown)

## What could we check in people?

The existing [DREAM database](https://doi.org/10.1038/s41467-025-61945-1) [report inventory](../dream_probe/inventory.tsv) has answer categories and recorded sleep stages. It does not give the five causes in this simulation. We asked a smaller question. Can a report category help distinguish waking from N2 sleep for someone held out of training? No EEG waveforms were analyzed here.

| French cohort | People with both stages | Wake records | N2 records | Joint sphere | Content sphere | Ordinary squared error |
|---|---:|---:|---:|---:|---:|---:|
| Include missing as its own category | 17 | 42 | 23 | 62.25% | 61.76% | 63.24% |
| Exclude missing before eligibility | 15 | 37 | 18 | 66.11% | 66.11% | 63.89% |

The first paired difference was **+0.49 percentage points**. Resampling the held-out people's scores gave a descriptive range of **−3.43 to +4.41** points. Both directions remain plausible. Only five reports in this subset were missing. Excluding them also changed which people qualified. We cannot attribute the difference between rows to a better scoring rule. This small check establishes no advantage for identifying control, experience or any neural mechanism.

## What should the next experiment change?

Use the [two-object proposal](../../reproducibility/dream_control/TEST.md) with an independent record of the route by which each answer was requested. Start by checking that both objects and the instruction can be recovered. Record whether a change was attempted, what happened to each object, whether the scene persisted, and whether an answer was obtainable. Keep a deliberately reported absence of experience separate from no answer.

1. **Could a reporting change alone reverse the result?** Randomize reporting order or route independently of the target. Include a neutral comparison and monitor interruption or arousal. A route can itself change recall.
2. **Does the conclusion transfer?** Fix the scoring rule on one route and test it unchanged on the other, holding out whole participants. Record every attempt. Compare both conditional and all-attempt scores with participant-level uncertainty.
3. **Which branch opens?** If the ranking follows the route, investigate reporting and recall before inferring loss of control. If the ranking stays stable across routes and the control manipulation can be verified independently, test selective change versus spillover. Stability alone cannot show what caused experience.

No part of this result establishes a hierarchy of consciousness, the source of a first-person perspective, ion transfer, or consciousness in an AI system.

## Inspect the evidence

- [All rules](methods.tsv) · [Every condition and subgroup](worlds.tsv) · [All families](families.tsv) · [Sphere separation and bounds](geometry.tsv)
- [Exact original, reversed and mixed expectations](population.tsv) · [All ten conditions for 50 examples](exact.tsv) · [Mixture checks](unknown_direction.tsv)
- [Human counts](counts.tsv) · [Held-out comparisons](human.tsv) · [Negative control flags](flags.tsv) · [Audit](audit.json) · [Ledger checksums](checksums.tsv)
- [First design](../../phases/405205-415204.md) · [Final designs](../../phases/895205-905204.md) · [Numerical ledgers](ledgers) · [Offline explorer](Explorer.html)

Prepared with AI assistance for Joe Lewis's UAD project. This is a computational design study. Independent replication and human validation remain open.

[Continue to the silent-state study](../silent_state/README.md) for correlated failures, an explicit undecided outcome and phase 1,000,000.
