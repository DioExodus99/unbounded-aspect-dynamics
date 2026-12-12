# Could someone use the ending to answer a question about the beginning?

**UAD phases 90,205–95,204.** The most informative next comparison is to let people taste just the beginning in a separate block. If people can still tell the samples apart, the missing ending cannot be supplying that answer. A separate full-sip test can then ask whether identical beginnings receive different judgments when the finish changes.

We reanalyzed existing reports and tested small mathematical models. We have no new tasting session, measurement of sodium in the mouth or evidence about how subjective experience arises. The 5,000 phases count parameterized questions in two families. They share participants, recipes or assumptions.

[First 250 reports](../../../phases/090205-090454.md) · [Primary comparison](../../../phases/092455-092704.md) · [First 250 model questions](../../../phases/092705-092954.md) · [Protocol fixed before scoring](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/e33bf56e562161e2d3a96ce6578d06df5cb84295) · [Reproduction and all eight perspectives](../../../reproducibility/taste_endings/README.md)

## The same net result came from different answers

In the public [Visalli and Béno workbook](https://doi.org/10.17632/3j6h7mrxnf.1), two recipes supplied the same programmed salt total. S13 delivered 80 more pump units in the first ten seconds, the same amount in the middle, and 80 fewer in the last ten. S12 included acid and S13 included lemon flavoring. They differ in more than timing. [Original methods](https://doi.org/10.1016/j.dib.2023.109271) · [Earlier recipe comparison](../redistribution/README.md)

| Programmed salt | First ten seconds | Middle ten | Final ten | Sum |
|---|---:|---:|---:|---:|
| S12 | 190 | 500 | 110 | 800 |
| S13 | 270 | 500 | 30 | 800 |

For 49 people, we compared whether they checked “salty” for each recipe at the beginning and finish, using the least restrictive recall threshold. At the beginning, 10 checked only S13 and one checked only S12, a net difference of nine people. At the finish, 13 checked only S13 and four checked only S12, again a net difference of nine. **Only four people singled out S13 in both periods.** This is why the two identical net differences do not establish that the same people supplied them.

| Salty at the beginning | Finish S12 only | Finish both or neither | Finish S13 only | People |
|---|---:|---:|---:|---:|
| S12 only | 0 | 1 | 0 | 1 |
| Both or neither | 2 | 27 | 9 | 38 |
| S13 only | 2 | 4 | 4 | 10 |
| Total | 4 | 32 | 13 | 49 |

A simple shortcut would predict that the recipe marked salty at the start is the opposite of the one marked salty at the finish. **2 of 49 people** supplied that exact pattern (4.1%, 95% Wilson interval 1.1%–13.7%). Of the 11 with a difference at the start, two reversed, four favored the same recipe both times and five had a tie at the finish. A tie here includes both selections and neither selection. The other 38 people had no beginning difference. Nobody was asked to rank the two recipes directly, and a label cannot reveal what strategy a person used. [Phases 92,460–92,464](092455-092704.tsv)

## Does knowing the later answer help reconstruct the earlier one?

We left out each taster, learned the three possible beginning outcomes from the others, then asked whether knowing the held-out person's finish improved that prediction. Smaller squared probability error is better. Each row uses a separate panel. The live panels used different tasks and a different clock, so the rows remain separate.

| Salty label, S12 vs S13 | Opposite directions | Different at start | Baseline error | With finish | Improvement |
|---|---:|---:|---:|---:|---:|
| Recall, any selection | 2/49 | 11/49 | 0.37171 | 0.37600 | −0.00429 |
| Live, dominant | 8/50 | 15/50 | 0.47358 | 0.47838 | −0.00480 |
| Live, check all | 4/50 | 15/50 | 0.45867 | 0.48466 | −0.02599 |

The added information increased error under this rule in all three panels. Deleting one person at a time moved the recall improvement from −0.01130 to +0.00399. This sensitivity range includes both signs. The finish could still influence memory. The model used only one binary descriptor per recipe, the setting was exploratory, and the data contain no measurement of the salt that reached a taster's tongue. A test with simultaneous oral measurements and randomized endings remains open.

[All 500 joint tables and 500 model cases](cases.json) · [Primary and live rows](092455-092704.tsv) · [Earlier salt timing study by Busch and colleagues](https://doi.org/10.1093/chemse/bjp007)

## Why the original pair cannot decide the question alone

Call the differences in delivered salt between samples during the start, middle and finish E, M and F. Equal total salt gives **E + M + F = 0**. If M is zero, knowing the finish is enough to calculate the beginning by changing the sign. A person could be sensitive to the beginning, or could favor the weaker finish, and the two rules could agree on every comparison. This statement is about inputs. It makes no claim about a taster's ability to measure them.

Moving the balancing amount into the middle lets us change the finish independently of the start. The curves below are illustrative paired schedules. Each has the same total, peak, trough, flow and duration. A and B label profiles, with presentation order to be randomized. The first two steps define the start and the last two define the finish.

![Four pairs of concentration steps with the same total. Three share one start contrast and differ in the finish. One has matching starts and different finishes.](schedules.png)

| Sample A relative to B | Choose the stronger start | Choose the weaker finish | Decisions on opposite sides of 50% in the model grid |
|---|---|---|---:|
| Lower finish (Opposite) | A | A | 0/125 |
| Equal finish (Level) | A | Tie | 0/125 |
| Higher finish (Together) | A | B | **110/125** |
| Starts match (Same start) | Tie | B | 0/125 |

The middle columns refer to ideal input schedules. The last column varies amplitude, persistence and clock error equally across a chosen grid. These are sensitivity counts, with no probability attached to how often any setting occurs in the world. In the remaining 15 Higher finish settings both rules leaned toward A. All 15 involved early scoring and persistence of 0.6 or 0.8. Verify the actual trace before assuming the two competing predictions separate.

For example, at amplitude 0.3, zero persistence and no clock offset, the Higher finish pair has areas +0.6, −1.2 and +0.6. The two illustrative rules assign A probabilities 0.953 and 0.047. At persistence 0.6 the areas in those windows are +0.240, −0.397 and +0.101. The probabilities move to 0.769 and 0.377. The remaining +0.057 area falls outside the scored windows. These are outputs of a chosen formula. They cannot estimate a human effect size or a sample size. [Phases 94,215–94,219 and 94,290–94,294](094205-094454.tsv)

**A limit survives all four designs.** Anyone who could integrate the entire remainder, including any washout, could still calculate E from −(M + F) when the complete totals match. Varying the middle separates two specific strategies. It cannot identify every possible strategy. Five [Lean proofs](../../../reproducibility/taste_endings/Closure.lean) cover the mirror case, the whole remainder, a missed tail, a shift of all three weights, and two recoverable relative weights under an additive model. These proofs formalize algebraic constraints. They supply no biological evidence.

## What to ask a sensory lab

1. **Check delivery first.** Can the lab measure the time course at the outlet and tell whether a same-sip oral sodium assay changes the task? Verify equal total mass and volume, flow, temperature, clock alignment, sampling effects and carryover before fitting a sensory model.
2. **Test the beginning alone.** In an independently randomized block, present only the two starting portions, then ask which tasted saltier. No ending should be presented before those answers. The shortened portions deliberately have unequal salt totals. This is a discrimination control and cannot replace the matched-total full-sip comparison.
3. **Test the complete sips.** Keep the original matched-total comparison. Add the Higher finish pair and a matching-start pair if feasible. Counterbalance position and line assignment. Retain identical repeats, longer-rest placements and a separate positive control. Predefine the primary outcome, sensitivity, participant-level analysis and rules for missing trials.
4. **Decide what to revise.** A preference after identical verified starts would implicate some later cue or reporting process. Success on the shortened samples shows the early difference is detectable. It leaves open whether people used that same information in complete sips. If delivery checks fail, resolve the equipment problem first.

[Existing laboratory proposal](../../../reproducibility/taste_awareness/LAB_DESIGNS.md) · [First matched-start and truncated control proposal](../../taste_pilot_controls/README.md#phase-46195) · [All phases in order](../../../phases/README.md)
