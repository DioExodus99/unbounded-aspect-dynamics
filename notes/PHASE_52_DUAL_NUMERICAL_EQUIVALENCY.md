# Phase 52 addendum — Computing the carryover result with two numerical readings

The project transcript supplied by Joe Lewis defines **Dual Numerical Equivalency (DNE)** as a working formalization of his proposal that one character can carry two readings through a calculation. The transcript explicitly describes a reconstruction of the idea after the original article could not be located. Source landmarks in the supplied text are lines 2433–2608 (ordered pairs, corresponding-entry arithmetic and ordinary scalars), and the operation and decoding discussion around lines 4567–5755. Its examples include $[2\mid5]+[3\mid7]=[5\mid12]$ in direct coordinates and $[u\mid v]\leftrightarrow[u\mid2^v]$ for the positive second-coordinate representation. The alphabetic GO/CHANGE relabeling used in an earlier discussion did not implement these numerical operations.

## Binding the two readings to measurements

For participant $i$ and lag $k$, let $r_{ik}$ be the fitted reaction-time effect divided by 1 ms and $a_{ik}$ the fitted accuracy effect divided by 1 percentage point. These are the two dimensionless numerical readings used in this application. The speed and accuracy readings come from the separately specified trial sets and regressions in the [Phase 52 analysis](PHASE_52_TRIAL_HISTORY.md). This assignment is specific to this task.

Represent the participant's result by $H_{ik}=[r_{ik}\mid2^{a_{ik}}]$. The transcript's encoded addition adds the left entries and multiplies the right entries. Consequently the equal-participant mean over 24 people is

$$
H_k=\left[\frac{\sum_i r_{ik}}{24}\;\middle|\;
\left(\prod_i2^{a_{ik}}\right)^{1/24}\right].
$$

Taking the base-2 logarithm of the right entry recovers the arithmetic mean of the accuracy effects. This works for negative accuracy effects: they are encoded by positive values below one. For example, an encoded value of 0.5 corresponds to a difference of −1 percentage point under the chosen scale. The two coordinates are never averaged together. No mixed-unit score is defined.

| Lag in trials | Encoded result | Decoded timing effect | Decoded accuracy effect |
|---:|---|---:|---:|
| 1 | [62.96586 ∣ 0.34994] | +62.97 ms | −1.515 percentage points |
| 2 | [13.37721 ∣ 0.61700] | +13.38 ms | −0.697 percentage points |
| 3 | [14.15201 ∣ 0.84756] | +14.15 ms | −0.239 percentage points |

The [reproducer](../reproducibility/phase52_dual_reading.py) refits each participant from the original trial archive using the Phase 52 regression. It then calculates the DNE mean from those fits, decodes it and checks all six numerical readings against the original analysis to an absolute tolerance of $10^{-10}$. The positive-coordinate arithmetic is an invertible change of representation. It preserves the observed effects and their original uncertainty. It supplies no independent empirical evidence or additional measurement of subjective experience.

Run with the same software and source archive as Phase 52:

```bash
python reproducibility/phase52_dual_reading.py SCM1_Task.zip
```

[Full-precision computed pairs](../results/phase52_dual_reading.json)
