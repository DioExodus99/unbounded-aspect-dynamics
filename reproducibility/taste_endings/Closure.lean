import UADSphericalDNE

/-! Integrated differences between two schedules. Only the algebra is certified. -/
namespace UAD.TasteEndings

/-- Equal total and matched middle force the opposite finish. -/
theorem mirror (e m f : ℝ) (equal : e + m + f = 0) (middle : m = 0) :
    e = -f := by linarith

/-- Any deterministic decision function gets identical input from the two rules. -/
theorem identical_readout {α : Type} (g : ℝ → α) (e m f : ℝ)
    (equal : e + m + f = 0) : g e = g (-(m + f)) := by
  have key : e = -(m + f) := by linarith
  exact congrArg g key

/-- Stopping early can leave a difference outside the scored windows. -/
theorem remainder (e m f tail : ℝ) (equal : e + m + f + tail = 0) :
    -(m + f) - e = tail := by linarith

/-- Adding the same weight to all three periods cannot change the linear contrast. -/
theorem shift (e m f a b c k : ℝ) (equal : e + m + f = 0) :
    (a+k)*e + (b+k)*m + (c+k)*f = a*e + b*m + c*f := by
  have h := congrArg (fun z : ℝ => k*z) equal
  dsimp at h
  linarith

/-- With start difference d, the mirror and together comparisons identify
    two weight differences in an additive score. Absolute weights stay free. -/
theorem solve (d a b c u v : ℝ) (hd : d ≠ 0)
    (opposite : u = d*(a-c)) (together : v = d*(a-2*b+c)) :
    (u+v)/(2*d) = a-b ∧ (v-u)/(2*d) = c-b := by
  rw [opposite, together]
  constructor <;> field_simp <;> ring

#print axioms mirror
#print axioms identical_readout
#print axioms remainder
#print axioms shift
#print axioms solve
end UAD.TasteEndings
