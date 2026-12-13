import UADSphericalDNE

namespace UAD.Quality
noncomputable section

def mixed (p q t : ℝ) := (1-t)*p+t*q
def change (p : ℝ) := (1-p)-p
def score (p a : ℝ) := (1 + a * (2*p-1))/2

theorem group_fixed (p q t : ℝ) :
    mixed p q t + mixed q p t = p + q := by unfold mixed; ring

theorem swap_gain (p q t : ℝ) :
    change (mixed p q t) = change p - 2*t*(q-p) := by
  unfold change mixed
  ring

/-- For sums of weighted gains and slopes, a positive slope gives an exact cutoff. -/
theorem cutoff (gain slope t : ℝ) (hs : 0 < slope) :
    0 ≤ gain - slope*t ↔ t ≤ gain/slope := by
  rw [le_div_iff₀ hs, mul_comm t, sub_nonneg]

theorem inverted_cost (p q : ℝ) (hq : 1/2 < q) :
    change (mixed p q 1) < 0 := by
  unfold change mixed
  linarith

theorem even_mix (p q : ℝ) :
    mixed p q (1/2) = mixed q p (1/2) := by unfold mixed; ring

theorem hidden_reversal (p a : ℝ) :
    score p a + score (1-p) a = 1 := by unfold score; ring

theorem equal_labels (p : ℝ) : (1/2)*p + (1/2)*(1-p) = 1/2 := by ring

theorem null_score (a : ℝ) : score (1/2) a = 1/2 := by unfold score; ring

theorem offset (x y : ℝ) (hx : x < 0) (hs : 0 ≤ x+y) : 0 < y := by linarith

theorem chart (a b : ℝ) :
    (X a b > Y a b ↔ a > b) ∧ X a b / (1-Z a b) = a ∧ Y a b / (1-Z a b) = b :=
  ⟨group_order a b, recover a b⟩

/-- Exploratory encoding of clean gain and its rate of erosion on the UAD sphere. -/
theorem chart_margin (gain slope t : ℝ) :
    0 ≤ X gain slope - t * Y gain slope ↔ 0 ≤ gain - t * slope := by
  have h := denom_pos gain slope
  unfold X Y
  rw [← mul_div_assoc, ← sub_div, le_div_iff₀ h]
  constructor <;> intro h₁ <;> linarith

theorem affine_margin (gain slope t : ℝ) :
    gain - slope*t = (1-t)*gain + t*(gain-slope) := by ring

theorem endpoint_suffices (gain slope t : ℝ) (h : 0 ≤ gain) (he : 0 ≤ gain - slope)
    (ha : 0 ≤ t) (hb : t ≤ 1) : 0 ≤ gain - slope*t := by
  rw [affine_margin]
  exact add_nonneg (mul_nonneg (sub_nonneg.mpr hb) h) (mul_nonneg ha he)

theorem quiet_sacrifice (p : ℝ) (hp : 1/2 < p) :
    score p (-1) < score p 1 := by unfold score; linarith

end
end UAD.Quality
#print axioms UAD.Quality.group_fixed
#print axioms UAD.Quality.swap_gain
#print axioms UAD.Quality.cutoff
#print axioms UAD.Quality.inverted_cost
#print axioms UAD.Quality.even_mix
#print axioms UAD.Quality.hidden_reversal
#print axioms UAD.Quality.equal_labels
#print axioms UAD.Quality.null_score
#print axioms UAD.Quality.offset
#print axioms UAD.Quality.chart

#print axioms UAD.Quality.chart_margin
#print axioms UAD.Quality.affine_margin
#print axioms UAD.Quality.endpoint_suffices
#print axioms UAD.Quality.quiet_sacrifice
