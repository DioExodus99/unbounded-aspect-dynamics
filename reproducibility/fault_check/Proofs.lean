import UADSphericalDNE

namespace UAD.FaultCheck
noncomputable section

/-- The target and separate reference must both be right or both wrong. -/
def reliable (p q : ℝ) := p*q+(1-p)*(1-q)
theorem product_identity (p q : ℝ) :
    2*reliable p q-1 = (2*p-1)*(2*q-1) := by
  unfold reliable
  ring

theorem better_than_coin (p q : ℝ) (hp : 1/2 < p) (hq : 1/2 < q) :
    0 < 2*reliable p q-1 := by
  rw [product_identity]
  exact mul_pos (by linarith) (by linarith)

/-- Masses u and v come from no-event and event cases for a crossing pair.
The event reverses the separate vote and exchanges its reliability. -/
theorem inversion_gain (u v h : ℝ) :
    ((1-h)*u+h*v) - (h*u+(1-h)*v) = (2*h-1)*(v-u) := by ring

theorem prefer_inversion (u v h : ℝ) (hh : 1/2 < h) :
    0 < ((1-h)*u+h*v) - (h*u+(1-h)*v) ↔ u < v := by
  have hp : 0 < 2*h-1 := by linarith
  rw [inversion_gain, mul_pos_iff_of_pos_left hp, sub_pos]

/-- x is mass reversed, y mass deferred, h the independent reference accuracy. -/
def absentScore (h x y : ℝ) := h*(1-x-y)+(1-h)*x+y/2

theorem harm (h x y : ℝ) :
    h - absentScore h x y = (2*h-1)*(x+y/2) := by
  unfold absentScore
  ring

theorem no_safe_change (h x y : ℝ) (hh : 1/2 < h) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (ok : h ≤ absentScore h x y) : x = 0 ∧ y = 0 := by
  have hn := sub_nonpos.mpr ok
  rw [harm] at hn
  have hp : 0 < 2*h-1 := by linarith
  have hp' : x+y/2 ≤ 0 := le_of_not_gt (fun hxy => (not_lt_of_ge hn) (mul_pos hp hxy))
  constructor <;> linarith

/-- Value of splitting a pattern into the two alarm outcomes. -/
theorem information (a b c d : ℝ) :
    max (a+c) (b+d) ≤ max a b + max c d := by
  exact max_le (add_le_add (le_max_left _ _) (le_max_left _ _))
    (add_le_add (le_max_right _ _) (le_max_right _ _))

/-- If costs are positive, prefer the option with more expected gain per cost. -/
theorem exchange (g h a b : ℝ) (ha : 0 < a) (hb : 0 < b) :
    h/b ≤ g/a ↔ h*a ≤ g*b := by
  exact div_le_div_iff₀ hb ha

theorem chart (a b : ℝ) :
    (X a b > Y a b ↔ a > b) ∧ X a b / (1-Z a b) = a ∧ Y a b / (1-Z a b) = b :=
  ⟨group_order a b, recover a b⟩

end
end UAD.FaultCheck
#print axioms UAD.FaultCheck.product_identity
#print axioms UAD.FaultCheck.better_than_coin
#print axioms UAD.FaultCheck.inversion_gain
#print axioms UAD.FaultCheck.prefer_inversion
#print axioms UAD.FaultCheck.harm
#print axioms UAD.FaultCheck.no_safe_change
#print axioms UAD.FaultCheck.information
#print axioms UAD.FaultCheck.exchange
#print axioms UAD.FaultCheck.chart
