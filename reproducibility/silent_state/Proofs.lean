import UADSphericalDNE

namespace UAD.SilentState
noncomputable section

/-- Probability of choosing A under A and under B. Random tie-breaking is permitted. -/
def hit (a b : ℝ) : ℝ := (a + (1-b))/2

theorem opposite (a b : ℝ) : hit a b + hit b a = 1 := by
  unfold hit
  ring

theorem guarantee (a b : ℝ) : min (hit a b) (hit b a) ≤ 1/2 := by
  have h := opposite a b
  rw [min_le_iff]
  by_cases ha : hit a b ≤ 1/2
  · exact Or.inl ha
  · exact Or.inr (by linarith)

theorem attainable (a : ℝ) : hit a a = 1/2 := by
  unfold hit
  ring

/-- w is the chance of orienting an independent anchor correctly. -/
def oriented (w t : ℝ) : ℝ := w*t+(1-w)*(1-t)

theorem gain (w t : ℝ) : oriented w t - 1/2 = (2*w-1)*(t-1/2) := by
  unfold oriented
  ring

theorem required (w t : ℝ) (ht : 1/2 < t) :
    oriented w t ≥ 3/5 ↔ 1/2 + (1/10)/(2*t-1) ≤ w := by
  have h : 0 < 2*t-1 := by linarith
  rw [add_comm (1/2 : ℝ), ← le_sub_iff_add_le, div_le_iff₀ h]
  unfold oriented
  constructor <;> intro h1 <;> nlinarith

/-- A strict common sign at both endpoints persists under all convex mixtures. -/
theorem robust (u v w : ℝ) (hu : 0 < u) (hv : 0 < v) (h0 : 0 ≤ w) (h1 : w ≤ 1) :
    0 < w*u + (1-w)*v := by
  rcases lt_or_eq_of_le h0 with h | h
  · exact add_pos_of_pos_of_nonneg (mul_pos h hu)
      (mul_nonneg (sub_nonneg.mpr h1) hv.le)
  · rw [← h]
    simpa using hv

theorem chart (a b : ℝ) :
    (X a b > Y a b ↔ a > b) ∧ X a b / (1-Z a b) = a ∧ Y a b / (1-Z a b) = b :=
  ⟨group_order a b, recover a b⟩
end
end UAD.SilentState
#print axioms UAD.SilentState.opposite
#print axioms UAD.SilentState.guarantee
#print axioms UAD.SilentState.attainable
#print axioms UAD.SilentState.gain
#print axioms UAD.SilentState.required
#print axioms UAD.SilentState.robust
#print axioms UAD.SilentState.chart
