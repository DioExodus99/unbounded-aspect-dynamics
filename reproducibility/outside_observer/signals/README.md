# When can an observer separate a sensory effect from reporting bias?

These twenty questions use constructed examples. No participant or sensor supplied the numbers. The channels are mathematical tests of what *would* be needed to distinguish explanations. Their existence, calibration and stability in real people remain open.

Run `python3 -B run.py` with Python 3.10 or newer and assertions enabled. The standard-library script checks 80 numerical claims and writes [questions.json](questions.json) beside itself. The numbers 41 through 60 are positions within this release. Each row has four checks and states a limit. Fractions and counts use exact arithmetic. Percentages given to fewer decimal places are rounded for reading.

## How to read the examples

Think of a centered taste target and a picture showing a touch on one side. A matched approach stops just short. The picture can appear during the target or later, before the answer. Either salt or a blank can be present. Among people who pick a side, the signed directional score is the percentage choosing the pictured side minus the percentage choosing the other side. Across all answers, dividing the count difference by the total number of responses gives a different score. Keep track of both denominators.

The first example subtracts approach from contact within each timing condition, subtracts the late difference from the during difference, then subtracts the blank result from the salt result. The seven background terms are a constant, the three individual indicators and their three pairwise products. The contrast removes these terms. It cannot separate two mechanisms acting in the same remaining combination. Write **W = S + U**, where S is an imposed contribution from felt location and U is an imposed contribution from reporting. In question 43 the toy score for that one salt condition is 8 + W, with a fixed three-quarter chance of choosing a side. Questions 43 and 44 consider the same pair of possibilities.

In later questions a second reading **M = aS + bU** has specified sensitivities a and b. These are assumed responses to the two causes. Establishing them would require information independent of the contested reports. Each example changes only the assumptions it describes and uses its own numerical inputs. The error bounds concern hard tolerances. The voting, variance and selection examples use specified probability laws. None is an estimated error rate or a recommendation for panel size.

## What the extra checks add

- Questions 41–45 examine contrasts, selection of directional answers, confidence, likelihood and changes over time.
- Questions 46–51 test how an extra reading can help or fail through unknown gains, gain uncertainty, a ceiling, a drifting offset or an untested interaction.
- Questions 52–56 distinguish worst-case error from average risk, compare repeated votes and matched errors, and test how many threshold comparisons would recover a discrete value.
- Questions 57–60 address missing answers, changing group composition, choosing a winner on noisy evidence and the limit of redundancy when one reading is damaged.

The final example requires three of four calibrated readings to be exactly correct. Two straight lines fitting three positions each would coincide on at least two distinct gains, so they must be the same line. Arbitrary errors in two readings can defeat that reasoning. Recovering S in this algebra only establishes a property of the specified model.
