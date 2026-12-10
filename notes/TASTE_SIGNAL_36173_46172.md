# Can a tasting signal predict how salty the same soup tastes to the same person?

**Phases 36,173–46,172.** People often gave different saltiness ratings to the same formulation. A model using two blood-oxygen signals measured during tasting made a small average improvement over a model using the packaging cue, trial order, and prior salt exposure. The improvement was uncertain and missed the prespecified success criterion. On a second task using scented lids, carrying over the signal coefficients made prediction worse for both soups.

## What was paired

Yinan Jiang and Nobuyuki Sakai recorded lateral-scalp functional near-infrared spectroscopy (fNIRS) and subsequent 1–7 ratings. In their packaging experiment, 30 participants each tasted four formulations under three packaging cues, for 360 matched tastings. We compared two ratings from the same person and the same formulation. The three possible cue differences share observations and contain two independent algebraic differences. Each test participant was excluded from all training for their fold. The author-provided tasting-period estimates were fitted from session recordings, so this is retrospective held-out prediction. A real-time decoder would require its own validation. [Original article](https://doi.org/10.3390/foods15213916) · [Source data and usage statement](https://doi.org/10.17605/OSF.IO/USY8X)

We checked the trial linkage against the separate behavioral source using participant, trigger, order, recipe, cue, recording identifier and both ratings. All 360 trials matched. **All 360 had a different condition code across the two files.** We used the authors’ joined file to translate between conventions and checked its oxygenated-hemoglobin columns against the standalone estimates. Nine missing person-channel combinations account for 108 missing entries per chromophore. The across-channel primary analysis retained all 30 participants. [Data checks](../reproducibility/taste_signal/data.py)

## The primary result

The context-only model had a root mean squared error of **1.110 rating points** when predicting a difference between two ratings. Adding median oxygenated and deoxygenated hemoglobin brought that to **1.097**. The improvement in mean squared error was **0.029 points²**, with an approximate 95% full-refit participant jackknife interval of **−0.121 to +0.178**. Three of the four held-out groups improved. Before scoring, we required improvement in all four and an interval above zero. A second implementation rebuilt the primary result from the original behavioral records and a separate numerical solver. [Frozen protocol](../reproducibility/taste_signal/PROTOCOL.md) · [Numeric results](../results/taste_signal/summary.json) · [Independent check](../reproducibility/taste_signal/verify.py)

| Formulation | People who changed their rating across cues | Average personal range on the 1–7 scale | Signal improvement in squared points |
|---|---:|---:|---:|
| Reduced-salt egg | 26/30 | 1.23 | −0.096 |
| Regular egg | 28/30 | 1.27 | −0.038 |
| Reduced-salt corn | 25/30 | 0.93 | +0.055 |
| Regular corn | 26/30 | 1.13 | +0.193 |

Across **105 of 120 person–recipe combinations**, the three ratings included at least two distinct scores. Packaging, trial history, sensory variation and rating noise could each contribute to a difference. As a behavioral check, regular recipes scored an average of 1.06 points saltier for egg and 1.11 points saltier for corn than the corresponding reduced-salt recipes, averaging cues within each person first. The fixed-recipe analysis asks the harder question of predicting differences that remain when the recipe is held constant.

## What the project’s math contributed

We applied UAD’s direct spherical Dual Numerical Equivalency (DNE) chart to standardized, signed oxygenated and deoxygenated hemoglobin estimates. This keeps both input readings recoverable and changes the distances between them. The 3-D chord distance obeys the following exact identity, where P is the UAD chart and D(a,b)=1+a²+b².

$$
\|P(a,b)-P(c,d)\|^2 =
\frac{4\big((a-c)^2+(b-d)^2\big)}{D(a,b)D(c,d)}.
$$

The same change in the original pair can therefore produce a smaller chord when its endpoints have larger magnitudes. Lean checked this identity and the exact dependence of the three cue contrasts. With these data the DNE prediction had an error of **1.118 points**, versus **1.097** for the ordinary two-signal model and **1.110** for context alone. The mathematical identity holds independently of which forecast performs best. [Lean proofs](../reproducibility/lean/README.md)

![Held-out mean squared error improvement for five signal representations, with approximate 95 percent participant jackknife intervals. All five intervals cross zero.](../results/taste_signal/model-comparison.png)

The point is the reduction in mean squared error relative to context, aggregating four recipes and 30 held-out people. Positive values indicate better prediction. Horizontal bars are approximate 95% participant jackknife intervals with full model refits. Each point uses the same set of 360 tastings.

## Did the corn result travel to another experiment?

After seeing the corn–egg difference, we froze a separate transfer test. In the paper’s other experiment, bacon and soy-sauce scents were applied to the lids of cups containing the same reduced-salt soup. We carried over the packaging experiment’s two signal coefficients, recalibrated the signal scale on training people for the different instrument and fitted the odor-task context on those people. The tested contrast was the difference in saltiness reported with the bacon lid versus the soy-sauce lid. It used 120 odor trials, 30 participants per soup, with 20 recording channels versus 34 in the packaging task. We did not assume that the participant pools were disjoint across experiments. [Odor-task design](https://doi.org/10.3390/foods15213916) · [Transfer protocol](../reproducibility/taste_signal/TRANSFER_PROTOCOL.md)

| Reduced-salt formulation | Context-only error | Error with transferred signal | Improvement in mean squared error |
|---|---:|---:|---:|
| Egg | 1.308 | 1.343 | −0.092 |
| Corn | 1.288 | 1.374 | −0.229 |

The corn advantage observed with packaging did not carry over to the odor task. Both instruments measured hemoglobin from the scalp, with different channel layouts and different cues. This test does not isolate which change accounted for the failed transfer. It was an exploratory follow-up, outside the 10,000 phases. [Transfer results](../results/taste_signal/transfer.json)

## What this resolves for UAD

The project now has physically measured responses linked to individual reports on the same tasting. It also has a measured limit on how well these particular responses predict differences between reports. Each formulation–cue combination was tasted only once per person, and the recording included expectation, handling and swallowing. The original study lacked short-separation channels for separating superficial blood flow. No direct oral sodium activity, individual ion trajectories or neuron spikes were measured. The origin of a point of view remains open.

The next discriminating observation would be repeated blind tastings of one formulation with the same cue, paired trial by trial with an oral sodium measurement, a time-aligned sensory signal, and the person's report. Repeating exactly the same cue would estimate how much ratings vary without changing it. Measuring sodium at the mouth on each trial would make it possible to ask whether a physical difference precedes the change in the report.

## Reading the phase count

The 10,000 phases are related analysis questions from one packaging dataset. They cross four formulations, 50 signal summaries, two rating targets, five ways to represent the signal, and five evaluation questions. Each has four held-out participant-group checks. The scent experiment adds a second task. [Browse all phase results](../results/taste_signal/README.md) · [Replay instructions](../reproducibility/taste_signal/README.md)
