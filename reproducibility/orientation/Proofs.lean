import UADSphericalDNE

namespace UAD.Orientation

/-- A direction-invariant rule reaching the best mean also reaches the best minimum.
a,b are any rival's two scores and c is the equal score in both directions. -/
theorem two_directions (a b c : ℝ) (h : (a+b)/2 ≤ c) : min a b ≤ c := by
  rw [min_le_iff]
  by_cases ha : a ≤ c
  · exact Or.inl ha
  · exact Or.inr (by linarith)

/-- Averaging a score with the score of its reversed version equalizes directions. -/
theorem equalize (a b : ℝ) :
    min ((a+b)/2) ((b+a)/2) = (a+b)/2 := by
  rw [add_comm b a, min_self]

/-- Every local agreement pattern contributes only the excess of the incorrect mass. -/
theorem excess (a b : ℝ) : max a b - a = max 0 (b-a) := by
  rcases le_total a b with h | h
  · rw [max_eq_right h, max_eq_right (sub_nonneg.mpr h)]
  · rw [max_eq_left h, max_eq_left (sub_nonpos.mpr h), sub_self]

/-- A locally irrelevant grouping cannot improve a reliable reference. -/
theorem independent (p r : ℝ) (hp : 0 ≤ p) (hr : 1/2 ≤ r) :
    max (p*r) (p*(1-r)) = p*r := by
  exact max_eq_left (mul_le_mul_of_nonneg_left (by linarith) hp)

/-- A binary direction estimate cannot guarantee more than chance across a full swap. -/
theorem full_swap (s : ℝ) : min s (1-s) ≤ 1/2 := by
  apply two_directions
  linarith

/-- Strict gain in a mixture of the expected paired fault and its absence. -/
theorem transfer (p g l : ℝ) (h : 0 < g+l) :
    0 < p*g-(1-p)*l ↔ l/(g+l) < p := by
  rw [div_lt_iff₀ h]
  constructor <;> intro a <;> nlinarith

theorem chart (a b : ℝ) : (X a b > Y a b ↔ a > b) ∧
    X a b / (1-Z a b) = a ∧ Y a b / (1-Z a b) = b :=
  ⟨group_order a b, recover a b⟩
end UAD.Orientation
#print axioms UAD.Orientation.two_directions
#print axioms UAD.Orientation.equalize
#print axioms UAD.Orientation.excess
#print axioms UAD.Orientation.independent
#print axioms UAD.Orientation.full_swap
#print axioms UAD.Orientation.transfer
#print axioms UAD.Orientation.chart
