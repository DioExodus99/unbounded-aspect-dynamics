# If two sips start the same, can their endings change what people remember?

**Phases 46,193–46,197 · Pilot design review, December 10, 2026**

Busch and colleagues already reported a timing effect in people. At equal total salt, brief pulses increased saltiness ratings when delivered early in their protocol. Experiment A can test how well that effect transfers to a blinded interval choice. The additional questions are whether sodium measured in the same tasting helps explain the choice, whether the end of the sip biases a judgment about its beginning, and what a pre-response EEG measurement adds. [Original human study](https://doi.org/10.1093/chemse/bjp007) · [Updated lab design](../../reproducibility/taste_awareness/LAB_DESIGNS.md)

The five questions below use twenty arithmetic or synthetic checks. They describe effects that a design allows. The numerical settings are illustrative, and the study has no new participants, mouth measurements, EEG or hardware calibration. One time bin is an arbitrary unit. Normalized concentration has a baseline of one. A laboratory would choose physical concentrations, durations and acceptance margins during calibration.

| Root | First branch and follow-up | Second branch and follow-up |
|---|---|---|
| [Separate timing from peak concentration](#phase-46193) | [Time the actual exposure](#phase-46194) → [exclude apparatus signals from EEG](#phase-46196) | [Look for influence from the ending](#phase-46195) → [account for lost choices](#phase-46197) |

## Phase 46193

**Can two samples have the same total salt and the same highest concentration while differing in early exposure?** Use six equal-volume, equal-duration segments. In the early profile the second segment is high and the fifth is low. In the late profile those two swap. The first and last segments are identical. The same six concentrations appear in both profiles. A flat sample remains a separate reference.

| Excursion from baseline | Total in each profile | Peak in each | Early minus late mean in first three bins |
|---:|---:|---:|---:|
| 0.10 | 6.00 | 1.10 | 0.0667 |
| 0.20 | 6.00 | 1.20 | 0.1333 |
| 0.30 | 6.00 | 1.30 | 0.2000 |
| 0.40 | 6.00 | 1.40 | 0.2667 |

**Who** supplies the check? A constructed pair of dispenser programs. **What** changes? The order of an above-baseline and below-baseline segment. **Where** must the match be verified? At the outlet and, for early exposure, at the oral sampling site. **Why** include the late version? An early pulse versus flat alone changes both timing and peak. **When** is early exposure scored? In the first three bins from physical arrival. **How** is mass matched? Equal flow and the same six concentration values give equal total mass. **If** tubing changes the peak differently by program, the lab must recalibrate. **Can** this separate timing from adaptation? Adaptation can be one explanation for an order effect. The design does not estimate it independently.

## Phase 46194

**How much of the intended early contrast could a clock error hide?** Pass the 0.30 excursion pair through an illustrative first-order sensor with a response time constant of half a bin. The physically aligned first-three-bin difference is 0.1883 normalized units. Start the analysis at the dispenser command and the following contrast is recovered if the fluid arrives late.

| Transit delay (bins) | Command-aligned difference | Fraction of aligned difference recovered |
|---:|---:|---:|
| 0.0 | 0.1883 | 100.0% |
| 0.5 | 0.1682 | 89.3% |
| 1.0 | 0.1135 | 60.3% |
| 2.0 | 0.0000 | 0.0% |

**Who** needs this check? The delivery and acquisition operators. **What** can fail? A precise command timestamp may precede fluid arrival. **Where** should the lab verify it? Measure the delivered trace at the intended contact position on a bench fixture, with a common timing reference for the oral assay and EEG. **Why** record each channel? Transit delay, mixing and sensor lag can differ by line. **When** should checks run? Across a full session, with both programs on both lines. **How** was this example calculated? By exact integration of the sensor response and an independent numerical check of the contrast. **If** delay varies within a session, a fixed offset can leave early measurements misaligned. **Can** this set a hardware requirement? The acceptable timing error must follow from the calibrated window and smallest exposure difference the lab intends to distinguish. [Synchronized solution delivery and time-intensity ratings](https://www.sciencedirect.com/science/article/abs/pii/S0165027015000758)

## Phase 46195

**Can the end of a sip alter an answer about its beginning?** A negative-control pair has the same three starting segments (1.0, 1.3, 0.7). One ends with (0.7, 1.0, 1.3) and the other with (1.3, 1.0, 0.7). Both have the same total and peak. An illustrative observer combines the mean of the first half and the final segment. The model demonstrates how a false early difference can arise despite a physically identical start.

| Weight given to final segment | Physical early difference | Modeled difference in reported score |
|---:|---:|---:|
| 0% | 0.00 | 0.00 |
| 10% | 0.00 | 0.06 |
| 25% | 0.00 | 0.15 |
| 50% | 0.00 | 0.30 |

**Who** would answer? The same participant under the same early-interval instructions. **What** is held fixed? Every programmed segment in the first half, plus the total salt and peak. **Where** is the discrepancy measured? Between actual early oral exposure and the participant’s choice. **Why** include this alongside identical pairs? Identical pairs expose position preference. These pairs test whether a later difference steers the early judgment. **When** is the answer collected? After both intervals, with a separate block of truncated pairs for which neither tail is delivered. **How** is the result scored? Counterbalance the position of the higher ending and estimate the participant-weighted fraction choosing it, with uncertainty. **If** the matched-prefix pair gives a consistent preference after verifying the physical match, late events or their cues are influencing the judgment. **Can** we identify a memory mechanism? Distinguishing memory, an overall impression and other late cues requires further evidence. The direct UAD chart stores each pair of normalized physical and modeled differences and decodes both exactly over the reals. [Existing Lean recovery theorem](../../reproducibility/lean/README.md)

## Phase 46196

**Could the delivery apparatus make two brain recordings appear coordinated?** Two independent model signals each receive a copy of a shared disturbance. Enumerating all eight equally likely combinations of three independent signs yields the correlations below.

| Shared amplitude divided by local amplitude | Underlying correlation | Recorded correlation |
|---:|---:|---:|
| 0.0 | 0.00 | 0.00 |
| 0.5 | 0.00 | 0.20 |
| 1.0 | 0.00 | 0.50 |
| 2.0 | 0.00 | 0.80 |

**Who** can check this before enrollment? The EEG lab and equipment operator. **What** can mimic coordination? A common signal in both recording channels. **Where** can it arise? From the recording setup, a shared reference, or an ordinary sensory response locked to delivery. A human taste-EEG study reported electrical noise from its tubing. **Why** use a phantom? Running the delivery system with an EEG test load can reveal some common electrical artifacts in the absence of neural activity. **When** should it run? With the same valves, time markers and acquisition settings as the planned recording. **How** should a lab separate alternatives? Cross delivery lines and programs, test water-only valve changes at constant flow, log the apparatus trace, and examine residual dependence after accounting for the common stimulus and individual channels. **If** the prespecified EEG feature appears on the phantom, address the artifact and repeat the bench test before interpreting it in people. **Can** a clean phantom prove neural interaction? Shared sensory drive and scalp mixing still need controls in participants. The table demonstrates a counterexample for ordinary correlation. Other coupling estimators need their own checks. [EEG tubing observation](https://pmc.ncbi.nlm.nih.gov/articles/PMC6392116/) · [Functional connectivity pitfalls](https://doi.org/10.3389/fnsys.2015.00175)

## Phase 46197

**Could missing choices change which interval appears to win?** Suppose 400 randomized comparisons were scheduled and 55% of captured choices favored the early-delivery profile. Assigning every missing choice first to one profile and then to the other gives the range consistent with the observed counts.

| Missing choices | Observed early choices / captured | Minimum over all assigned | Maximum over all assigned |
|---:|---:|---:|---:|
| 0 | 220 / 400 | 55.00% | 55.00% |
| 20 | 209 / 380 | 52.25% | 57.25% |
| 40 | 198 / 360 | 49.50% | 59.50% |
| 80 | 176 / 320 | 44.00% | 64.00% |

**Who** contributes to the target? All assigned participants, each given the same weight in the planned trial. The example uses equal numbers of assigned comparisons per person. **What** goes missing? A choice may be unavailable, while a separate trial may have a valid choice and unusable EEG. **Where** are losses logged? In separate columns for behavior, exposure and EEG, with a reason and timestamp. **Why** retain behavior-only trials? A poor electrode trace need not erase an otherwise valid choice. **When** can a nominal 55% be compatible with chance? With 40 missing in this example, the possible range includes 50%. **How** are the bounds obtained? Enumerate all possible allocations of the missing binary outcomes. Compute bounds within each person then average for the primary participant-weighted result. **If** a person gives no responses, retain their range of zero to one in the all-assigned sensitivity analysis. **Can** bounds replace statistical uncertainty? They describe missing-outcome uncertainty only. Also report participant-level sampling uncertainty, missingness by condition and feasible reasons.

## Before the first human session

1. Run the mirrored salt profiles across both physical lines and an EEG test load. Retain measured peaks, total dose, early exposure and onset delays. Fix the acceptable error margins from a separate calibration.
2. Add the matched-start, different-ending control and a truncated comparison block. Balance order and line assignment. Use sufficient spacing from calibration to address carryover and verify the two measured oral starting profiles agree within a prespecified tolerance. Track the resting and pre-interval oral sodium level, rinsing and recent swallowing. Human recordings have found that raising salivary sodium under chewing stimulation reduced salt taste sensitivity under the tested conditions. [Salivary sodium and taste sensitivity](https://pubmed.ncbi.nlm.nih.gov/8778841/)
3. Keep the main early-versus-late salted pair and its participant-weighted choice outcome primary. Analyze the ending control separately. Lock the time window, missing-outcome rules and scoring plan before opening the blind. Bench examples have no evidential weight about a first-person point of view.

[Check outputs](checks.json) · [Reproduction script](../../reproducibility/taste_pilot_controls/checks.py)

From the repository root, run the following with Python 3.10 or later.

```sh
python reproducibility/taste_pilot_controls/checks.py /tmp/taste_pilot_checks.json
```
