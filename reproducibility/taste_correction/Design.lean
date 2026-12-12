import UADSphericalDNE

namespace UAD.TasteCorrection
noncomputable section

/-- Direct sphere for scaled start and finish contrasts. -/
def den (a b : ℝ) : ℝ := 1 + a^2 + b^2
def sx (a b : ℝ) : ℝ := 2*a / den a b
def sy (a b : ℝ) : ℝ := 2*b / den a b

theorem rank_test (a b c d : ℝ) :
    sx a b * sy c d - sy a b * sx c d = 0 ↔ a*d - b*c = 0 := by
  have h : den a b ≠ 0 := by unfold den; positivity
  have k : den c d ≠ 0 := by unfold den; positivity
  unfold sx sy
  field_simp
  constructor <;> intro e <;> nlinarith

def score (b c h x y : ℝ) : ℝ := (b*x + c*y + h*x*y)/2

/-- Opposite and concordant diagonals both hide interaction. -/
theorem diagonals (b c h : ℝ) :
    score b c h 1 (-1) - score b c h (-1) 1 = b-c ∧
    score b c h 1 1 - score b c h (-1) (-1) = b+c := by
  unfold score
  constructor <;> ring

/-- The two diagonals and one edge identify all three coefficients in this model. -/
theorem recover (b c h u v w : ℝ)
    (hu : u = score b c h 1 (-1) - score b c h (-1) 1)
    (hv : v = score b c h 1 1 - score b c h (-1) (-1))
    (hw : w = score b c h 1 1 - score b c h (-1) 1) :
    (u+v)/2=b ∧ (v-u)/2=c ∧ w-(u+v)/2=h := by
  rw [hu,hv,hw]
  unfold score
  constructor
  · ring
  constructor <;> ring

/-- Varying a start with a fixed ending necessarily changes total mass. -/
theorem fixed_finish (x y z : ℝ) (h : x + z = y + z) : x = y := by linarith

/-- Every assignment of unknown binary responses lies between the extreme completions. -/
theorem missing_bounds (w t m n : ℝ) (hp : 0 < n) (ht : 0 ≤ t) (hm : t ≤ m) :
    w/n ≤ (w+t)/n ∧ (w+t)/n ≤ (w+m)/n := by
  constructor
  · exact (div_le_div_iff_of_pos_right hp).mpr (by linarith)
  · exact (div_le_div_iff_of_pos_right hp).mpr (by linarith)

#print axioms rank_test
#print axioms diagonals
#print axioms recover
#print axioms fixed_finish
#print axioms missing_bounds
end
end UAD.TasteCorrection
