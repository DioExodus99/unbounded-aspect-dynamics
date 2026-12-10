# Lean proofs for spherical Dual Numerical Equivalency

The original twelve theorems in [UADSphericalDNE.lean](UADSphericalDNE.lean) formalize the established UAD chart for two scaled readings and the bounds on what two separate binary frequencies determine. Each theorem has a proof term checked by Lean 4.19.0 against the pinned mathlib release. [The original UAD relation](../../notes/PHASE_1353_SPHERICAL_DNE.md) uses direct readings. Decode any historical base-2 second reading and declare physical units or scales before applying the chart.

| Statement | Lean declaration |
|---|---|
| The denominator is positive and projected points lie on the unit sphere. | `denom_pos`, `unit_sphere` |
| The factor relating chart coordinates to the readings is positive and the north pole is excluded. | `scale`, `below_north` |
| The original relation holds, both readings are recoverable, and distinct pairs cannot have the same coordinates. | `binding`, `recover`, `injective_readings` |
| The constant-second-reading circle holds exactly when the second reading is the stated value. | `constant_second` |
| Comparing X and Y preserves the order of the two scaled readings. | `group_order` |
| Given binary marginal probabilities a and b, a joint frequency t is feasible precisely between max(0,a+b−1) and min(a,b). The four cell weights have the stated marginals and sum to one. | `joint_bounds`, `joint_margins` |
| The same readings ½ and ½ allow both perfect opposition and perfect agreement. | `opposite_dependence_same_readings` |

The last example is the practical connection to the research question. Suppose a molecular event and a sensory report each occur half the time. They could coincide every time or never coincide. The reported frequencies give exactly the same DNE point in both cases. A paired measurement, or an independently justified assumption about the joint process, is needed to select between them. For quantities from unrelated experiments, even the choice of a shared population requires justification.

To check the module with Lean and Lake installed, enter this directory and run:

```sh
lake exe cache get Mathlib/Tactic/FieldSimp.lean Mathlib/Tactic/Ring.lean Mathlib/Tactic/Linarith.lean Mathlib/Tactic/Positivity.lean Mathlib/Data/Real/Basic.lean
lake build
lake env lean Audit.lean
```

The audit prints the axioms of each declaration. The original twelve use at most the standard mathlib foundations `propext`, `Classical.choice` and `Quot.sound`; none uses a proof placeholder or a UAD-specific axiom. The theorems concern real numbers. The empirical program separately checks the recorded coordinates to numerical tolerance. The square-root probability averaging model is a different map, evaluated by held-out prediction in this release.

[Lean language reference](https://lean-lang.org/doc/reference/latest/) · [Mathematics in Lean](https://leanprover-community.github.io/mathematics_in_lean/) · [Versioned mathlib](https://github.com/leanprover-community/mathlib4/tree/c44e0c8ee63ca166450922a373c7409c5d26b00b)

## Paired tastings

Phases 36,173–46,172 add two checked theorems to the same module. `chord_distance_sq` gives the exact factor by which the chart changes squared distances between two pairs of readings. This matters when using Euclidean regression on chart coordinates. `cue_contrast_closure` proves that the regular-minus-plain and reduced-minus-plain differences determine the regular-minus-reduced difference. Treating the three comparisons as three independent pieces of evidence would count the same tasting more than once. Both declarations passed the axiom audit above. [Paired tasting report](../../notes/TASTE_SIGNAL_36173_46172.md)

## Agreement on a repeated tasting

For phases 46,198–50,197, `distinct_pair_agreement` proves the difference between same-person agreement and agreement across all different-person pairings. For joint counts a (neither), b (repeat only), c (first only), d (both), with n = a+b+c+d and n greater than one, the difference equals 2(ad−bc)/[n(n−1)]. A point on the direct UAD sphere encodes the first and repeat rates. To recover this agreement difference, the observed joint counts or equivalent additional information are needed. The audit also checks this theorem under Lean 4.19.0 using the pinned mathlib. [Taste repeatability results](../../results/taste_repeats/README.md)
