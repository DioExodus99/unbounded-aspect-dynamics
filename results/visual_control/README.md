# Can two controls separate a sensory shift from copying a cue?

**The strongest warning is dependence.** Out of 100,000,000 synthetic settings, 410,788 passed when half the cases had common response noise. Zero reached the 55% accuracy requirement in all three primary conditions when the two tasks had independent noise. An apparent gain from two tasks can depend on how their errors are linked.

[Plan](../../reproducibility/visual_control/PLAN.md) · [Block index](../../phases/visual_control/README.md) · [Replay](../../reproducibility/visual_control/README.md) · [Summary](summary.json) · [Means](means.csv) · [Verification](verification.json)

## One question and two rival explanations

If a person sees a touch near one side of a tongue image and marks the same side on a diagram, they may have experienced a shift in the location of taste. They could also be reporting what they saw. A concurrent cue and a map response alone can be generated exactly by either mechanism in this model. Consider two separate checks on randomized trials.

- Show the picture only after the target taste has ended, then collect a location judgment. A late effect can reflect response bias, memory or lingering sensation.
- After the original cued target, ask which of two comparison samples with no cue matches its perceived location. A person might still select based on visual memory or task expectations.

The generator labels in this study are assumptions. The classifier knows the two nominal probability tables. No human data fit them. Use a preliminary sensory calibration to test whether neutral, physically displaced and uncertain responses can be distinguished. An actual task should allow centered, diffuse and uncertain reports. If an instrument cannot independently reproduce the intended positions or the task has little repeatability, stop the location claim.

## Finite-grid results

The exact screen requires at least 55% joint balanced accuracy with at least 50% coverage for the nominal, centered and weakened-cue environments, plus at least chance under loss of control specificity. The intended directions held in 40,960,000 settings. All 410,788 passes were in that subset. Just 19,940 also beat the better single task by at least a percentage point across the first three environments. When the two controls became less specific, the joint decision fell below chance for 30,373,188 of the full 100 million, including 18,521,080 in the intended-direction subset.

The simulation with 106,496 paired cases per setting passed 631,655 times. Among the exact passes, 82,467 were missed by sampling. Another 303,334 sampled passes failed the exact screen. This illustrates threshold noise and the risk of selecting a winner from many sampled settings. No replicate provides evidence about how common either mechanism is in people.

## What if the error relationship changes?

An [exploratory recalculation](dependence.json) kept each of the 410,788 successful classifiers frozen and varied the weight of the common-noise component. With the same action for each observed pattern, accuracy and coverage vary linearly in that weight. Intersecting all required inequalities gives an admissible interval for each classifier.

| Common-noise weight | Original passes retained |
|---:|---:|
| 0% | 0 |
| 10% | 2,912 |
| 20% | 25,736 |
| 30% | 91,076 |
| 40% | 221,824 |
| 50% | 410,788 |

The median minimum weight was 39.05%. The smallest was 2.68% at ID 1,061,192,594. This weight is the probability of sharing a random threshold. It is not a correlation coefficient, an estimate of human error or a biological constant. Results track original passes only. A new classifier trained with a different dependence law could behave differently.

Equalizing response laws, removing the cue terms or repeating only the concurrent map response gave exactly chance performance. Exchanging the generator labels preserved observations and reversed the advantage. The likelihood chart preserved every decision. The useful laboratory question is whether control tasks have independent validation against known physical changes, with trial order and response mappings varied across blocks. No conclusion about conscious experience follows from passing these synthetic comparisons.
