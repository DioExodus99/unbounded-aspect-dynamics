# What an outside observer can establish

**An observer can sometimes infer a necessary physical or informational condition for a specified ability. Whether the system has a first-person experience remains unresolved.** The four checks below separate a physical ambiguity, a positive result about memory, an alternative route for the same answers, and the logical limit of relying on reports.

## 1. Physical alternatives that look identical

Let p be the rate of completed cycles in an ideal sodium–potassium pump. Let u be inward sodium leakage and v outward potassium leakage. Then net sodium outward is 3p − u and net potassium inward is 2p − v. The [two cases](balance.csv) (8,15,12) and (13,30,22) give the same net flows of 9 and 4. At 50 kJ per mole of ATP with one ATP per cycle, rates in fmol/s give 400 and 650 pW of chemical input. Another net current measurement cannot tell these cases apart under the same two-ion accounting. A calibrated pump-specific measurement could. [Physical assumptions and tests](../pump/README.md)

## 2. A capacity that a delay task really does require

Imagine a system looking at three locations in turn. Each location has a mark to the system’s left or right. After all three observations have ended, the system gets a cue identifying one location. It must return the side that was marked there.

Assume every one of the eight possible input patterns can occur with each of the three cues. The cue is unavailable during encoding. Only one retained state passes information about the pattern across the delay. This includes every relevant internal resource the decoder can use. The property tested is reliable correctness on all possible queries, rather than an observed perfect score in a short run.

If two distinct patterns leave the same state, some position differs. Ask about that position. With the same cue and the same state, the decoder cannot always return both correct answers. Thus at least eight distinguishable states are necessary. Storing the three bits and reading the requested bit proves sufficiency for the task. Having a state space of size eight alone does not guarantee that a particular device uses it well.

The finite calculation gets the best score for each memory size. Each state gives three possible responses, one per cue. This is a binary string of length three. Duplicate response strings add nothing, so there are 255 nonempty sets of distinct responses to test. For each input select the response string that differs in the fewest positions. All 24 input and cue combinations are equally weighted. The best scores are 12, 18, 19, 20, 21, 22, 23 and 24 as the number of states increases from one to eight. Each is an optimum over deterministic encoders and decoders under these assumptions. Random choices independent of the input cannot improve the average beyond the best fixed choice of random tapes, with no external signal passing information across the delay. [All optima and witnesses](access.csv)

## 3. Where is the information?

The [same 24 correct outputs](routes.csv) occur if the three observations remain available in an outside record. The system itself can then have just one fixed internal delay state. The outside record has taken over storage. Replacing the record with zeros reduces that implementation to 12 correct. If the question arrives early, two internal states suffice to carry the answer bit. These alternatives explain why an observed score cannot locate a memory unless information routes and timing are established. They say nothing about whether retaining three bits involves experience.

## 4. Even a perfect association with reports leaves a logical gap

Let P be a binary physical feature, R a binary report and X a proposed binary indicator of experience. These are invented symbols for a test of the inference. In 16 cases P and R are both absent. In 16 they are both present. Count how many assignments of the **unseen** X are consistent with an imposed allowance for report errors. Necessity means X implies P. Sufficiency means P implies X. The tests concern these 32 cases only.

| Maximum disagreements between X and R | Both hold | Necessary only | Sufficient only | Neither | Total |
|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 0 | 0 | 0 | 1 |
| 1 | 1 | 16 | 16 | 0 | 33 |
| 2 | 1 | 136 | 136 | 256 | 529 |

The case with zero disagreements stipulates a perfect report. Allow one missed experience among the 16 negative reports and necessity fails. Allow one false positive among the 16 positive reports and sufficiency fails. Allow one of each and both fail together in 16 × 16 ways. Neither changing X in a thought model nor counting possibilities estimates the prevalence of report errors. Even direct agreement in all 32 cases would leave untested cases and causal claims open. [Enumeration](labels.csv)

### What could move the boundary?

Specify the proposed physical condition, the task, when the information can enter and a credible alternative explanation. Predict where the alternatives disagree. Test that prediction on held-out systems or people, and measure both reporting demands and independent indicators. Establish what each indicator measures before interpreting it as evidence about experience. The choice of a binary X is an assumption for a counterexample. This is no proof that subjective experience must remain unknowable.

[Run the calculations](run.py) with Python 3.10 or newer and ordinary assertions. Inputs are given in the script. All four checks are mathematical or synthetic.
