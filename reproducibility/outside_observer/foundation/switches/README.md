# Can a changing signal reveal hidden pump activity?

**A balanced sequence can recover the part that changes with an input. A steady background can remain hidden forever.** This is a mathematical supplement using invented readings. The four drive labels are abstract inputs, with no claim that a biological pump follows the stipulated law.

## Two views of the same cycle

At equally spaced time slots assign a label j in {0, 1, 2, 3}. Assume the cycle rate is

    p(j) = F + C r^j       with F ≥ 0, C > 0, 0 < r < 1.

Here F is the constant floor, C the responsive component at label zero and r a fractional response. All rates use fmol/s. Normalize outward sodium flux by three and inward potassium flux by two, using the complete-cycle convention from the [ion routes study](https://github.com/DioExodus99/unbounded-aspect-dynamics/blob/main/notes/ION_ROUTES_7056_10055.md). Both readings then use cycle-equivalent units.

    sodium net outward / 3 = p(j) − L_N(t)
    potassium net inward / 2 = p(j) − L_K(t)

The two normalized backflows L can differ. Assume each is an unknown quadratic or lower polynomial of time over the full record. The assumed response depends only on the current label. A delayed response, switching transients or a direct effect of a label on the leak can violate these assumptions.

## Why 24 time slots?

In this design the analyst takes an ordinary mean within each label, with the same number of slots per label. These groups have identical time sums and identical squared-time sums.

| Label | Time slots, numbered from zero | Count | Sum | Sum of squares |
|---|---|---:|---:|---:|
| 0 | 0, 8, 10, 12, 17, 22 | 6 | 69 | 1,081 |
| 1 | 1, 6, 11, 13, 15, 23 | 6 | 69 | 1,081 |
| 2 | 2, 4, 9, 16, 18, 20 | 6 | 69 | 1,081 |
| 3 | 3, 5, 7, 14, 19, 21 | 6 | 69 | 1,081 |

A quadratic has terms proportional to 1, t and t². The mean contribution of every such term is the same across the four groups. Subtracting two group means therefore removes the entire quadratic. This property survives a change of time origin or units.

[The search](search.csv) tests every possible length from four through 24 divisible by four. A candidate group must contain exactly one quarter of the slots, time sum and squared-time sum. The code checks every subset with the required number of slots and every disjoint covering by four qualifying groups. At 16 slots only two groups qualify. At 4, 8, 12 and 20 none do. At 24 there is exactly one partition up to relabelling. This proves minimality **for consecutive equally spaced slots, equal group sizes and unweighted means**. Other estimators or uneven sample times pose different questions.

## Recover the changing part and predict a withheld label

For either channel let zⱼ be its normalized mean at label j. Then zⱼ = F − mean leak + C rʲ. Define A = z₀ − z₁ and B = z₁ − z₂. Because A = C(1 − r) and B = rA, the calculation is

    r = B/A            C = A²/(A − B)            predicted z₃ = z₂ − B²/A.

Require 0 < B < A. Label 3 is excluded from the calculation. This checks a withheld input level interwoven throughout the series, rather than predicting a later time.

| Normalized reading | z₀ | z₁ | z₂ | Predicted z₃ | Observed z₃ |
|---|---:|---:|---:|---:|---:|
| Sodium | 3 | −1 | −3 | −4 | −4 |
| Potassium | 2 | −2 | −4 | −5 | −5 |

Both channels recover C = 8 and r = ½. The two offsets are −5 and −6. Negative readings indicate net movement against our positive reporting direction. All constructed leak magnitudes and pump rates remain nonnegative.

## What stays hidden?

- **Two different floors.** A floor of zero with mean normalized leaks 5 and 6, and a floor of five with leaks increased everywhere by five, yield identical full records. The cycle rates at label zero are 8 and 13. Even perfect agreement on the fourth label cannot choose between them.
- **Independent bounds can help.** Each reading reveals L(t) − F after subtracting the observed normalized value from C rʲ. Nonnegative leaks impose a lower limit on F at every slot. If both mean normalized leaks have a separately justified upper limit of 8, then F + 5 ≤ 8 and F + 6 ≤ 8. Every F in [0, 2] fits this record. A cap of 5 makes the assumptions inconsistent. See [the hypothetical limits](floor.csv). No empirical cap is supplied here.
- **A changing leak can impersonate the entire response.** Replace the original pump by a constant rate of 8. Add 8 − 8(½)ʲ to each original normalized leak. This reproduces every sample on both channels exactly. The inferred response depends on ruling out a direct label effect on backflow.
- **Failure of the prediction.** Adding ¼ only to the label 3 pump rate makes the observed value exceed its prediction by ¼ on both channels. An added cubic drift in the sodium leak gives a residual of about −0.209 on sodium alone. A discrepancy flags a broken premise without assigning its cause.
- **A correction for cubic drift.** Follow the 24 slots by the reverse sequence. Each time t pairs with 47 − t. Their cubed-time sum is quadratic in t, so the original matching also cancels cubic drift on the 48 slots. Lower powers still balance. The cubic example now has zero residual. This assumes a single cubic polynomial over the entire extended record.
- **A numerical limit.** A − B = C(1 − r)² becomes small as r approaches one. Two [constructed cases](sensitivity.csv), C = 8 with r = 0.99 and C = 16 with r = 0.995, have identical first two normalized readings. The other two readings differ by only 0.0004 and 0.001194. Exact recovery offers little assurance when measurement errors can hide that difference.

## Replay

Run `python3 -B switches.py` here with Python 3.10 or later and ordinary assertions. The script regenerates all five CSV files using exact fractions. [Records](records.csv) includes the hidden pump and unnormalized leaks for verification. Only the time, label and last two net-flux columns enter the recovery. [Recovery](recovery.csv) gives the twenty channel results. The model tests an inference rule with synthetic examples and supplies no evidence of subjective experience.
