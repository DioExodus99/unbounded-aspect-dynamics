import UADSphericalDNE

namespace UAD.DreamControl

/-- A single item's marginal difference identifies an imbalance, not each cell. -/
theorem discordant_gap (onlyA both onlyB : ℝ) :
    (onlyA + both) - (onlyB + both) = onlyA - onlyB := by ring

/-- The printed classifications imply one possible reconstruction, conditional
on common denominators, thresholds and the definition of the first-only group. -/
theorem reconstruction (both other : ℕ) (ha : 1537 + both = 3242)
    (hb : both + other = 1829) : both = 1705 ∧ other = 124 := by omega

/-- A reported experience in excess of a measured ability forces unmatched mass. -/
theorem unmatched (a b t : ℝ) (h : feasible a b t) :
    max 0 (a-b) ≤ a-t ∧ a-t ≤ min a (1-b) := by
  unfold feasible at h
  rw [max_le_iff, le_min_iff]
  obtain ⟨h₁,h₂,h₃,h₄⟩ := h
  constructor <;> constructor <;> linarith

/-- One fifth can be observed with either one or five necessary model gates. -/
theorem same_product : (1/5 : ℝ) = (1/2)*(4/5)*(4/5)*(5/6)*(3/4) := by norm_num

/-- Under a strict ladder with monotone readouts, two levels cannot reverse
the ordering of planning and execution. -/
theorem crossed {s t : ℝ} {p e : ℝ → ℝ} (hp : Monotone p) (he : Monotone e)
    (h1 : p s > p t) (h2 : e s < e t) : False := by
  rcases le_total s t with h | h
  · exact (not_le.mpr h1) (hp h)
  · exact (not_le.mpr h2) (he h)

/-- Global changes cancel from the target-minus-distractor score. -/
theorem selective (target other both : ℝ) :
    (target + both) - (other + both) = target - other := by ring

/-- Overall target hits may coincide for any two different spillover rates. -/
theorem spill (h b₁ b₂ : ℝ) :
    (h-b₁) + b₁ = (h-b₂) + b₂ := by ring

theorem chart (a b : ℝ) :
    (X a b > Y a b ↔ a > b) ∧ X a b / (1-Z a b) = a ∧ Y a b / (1-Z a b) = b :=
  ⟨group_order a b, recover a b⟩
end UAD.DreamControl
#print axioms UAD.DreamControl.discordant_gap
#print axioms UAD.DreamControl.reconstruction
#print axioms UAD.DreamControl.unmatched
#print axioms UAD.DreamControl.same_product
#print axioms UAD.DreamControl.crossed
#print axioms UAD.DreamControl.selective
#print axioms UAD.DreamControl.spill
#print axioms UAD.DreamControl.chart
