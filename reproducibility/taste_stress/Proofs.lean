import UADSphericalDNE

namespace UAD.PulseOrder
noncomputable section

def step (r x y : ℝ) := r*x + (1-r)*y
def terminal (r a s : ℝ) :=
  step r (step r (step r (step r 0 a) (-a)) (-(s^2)*a)) (s^2*a)

/-- A pulse and its reversal have no signed mass difference from baseline. -/
theorem mass (a s : ℝ) : a + (-a) + (-(s^2)*a) + s^2*a = 0 := by ring

theorem mistuned (a r s : ℝ) :
    terminal r a s = a*(1-r)^2*(s^2-r^2) := by
  unfold terminal step
  ring

theorem reset (a r : ℝ) : terminal r a r = 0 := by
  rw [mistuned]
  ring

/-- Equal and opposite early readings do not identify which slot a rule used. -/
theorem inverse_second {T : Type} (f : ℝ → T) (a : ℝ) :
    f a = f (-(-a)) := by simp

/-- At an unmodeled carry a compensator can leave more residue than a doublet. -/
theorem overshoot (r s a : ℝ) (hr : r < 1) (ha : 0 < a) (hs : 2*r^2 < s^2) :
    -terminal r a 0 < terminal r a s := by
  rw [mistuned, mistuned]
  have pos : 0 < a*(1-r)^2 := by
    have ht : 0 < 1-r := by linarith
    positivity
  have h : r^2 < s^2-r^2 := by linarith
  have k := mul_lt_mul_of_pos_left h pos
  nlinarith

/-- The same two linear filters in opposite orders produce the same second-bin output. -/
theorem blind_order (a b r s : ℝ) :
    step s (step s 0 (step r 0 a)) (step r (step r 0 a) b) =
    step r (step r 0 (step s 0 a)) (step s (step s 0 a) b) := by
  unfold step
  ring

theorem repeat_variance (p q w : ℝ) :
    w*p^2+(1-w)*q^2-(w*p+(1-w)*q)^2 = w*(1-w)*(p-q)^2 := by ring

#print axioms mass
#print axioms mistuned
#print axioms reset
#print axioms inverse_second
#print axioms overshoot
#print axioms blind_order
#print axioms repeat_variance
end
end UAD.PulseOrder

namespace UAD.PulseOrder
noncomputable section

/-- Balance relative residual at the endpoints l and u of squared carry. -/
theorem balance (l u : ℝ) (hl : 0 < l) (hu : 0 < u) :
    (2*l*u/(l+u))/l - 1 = (u-l)/(l+u) ∧
    1 - (2*l*u/(l+u))/u = (u-l)/(l+u) := by
  have hp : l+u ≠ 0 := by positivity
  constructor <;> field_simp <;> ring

/-- A smaller uniform error is impossible even at just the two endpoints. -/
theorem lowerBound (l u c e : ℝ) (hl : 0 < l) (hu : 0 < u)
    (lo : c/l - 1 ≤ e) (hi : 1 - c/u ≤ e) :
    (u-l)/(l+u) ≤ e := by
  have x : c ≤ (e+1)*l := (div_le_iff₀ hl).mp (by linarith)
  have y : (1-e)*u ≤ c := (le_div_iff₀ hu).mp (by linarith)
  apply (div_le_iff₀ (by positivity : 0 < l+u)).mpr
  linarith

/-- A nonnegative correction meeting both endpoint inequalities covers the interval. -/
theorem within (l u c e t : ℝ) (hl : 0 < l) (hc : 0 ≤ c)
    (lo : c/l - 1 ≤ e) (hi : 1 - c/u ≤ e) (left : l ≤ t) (right : t ≤ u) :
    c/t - 1 ≤ e ∧ 1 - c/t ≤ e := by
  have ht := lt_of_lt_of_le hl left
  have x : c/t ≤ c/l := div_le_div_of_nonneg_left hc hl left
  have y : c/u ≤ c/t := div_le_div_of_nonneg_left hc ht right
  constructor <;> linarith

#print axioms balance
#print axioms lowerBound
#print axioms within
end
end UAD.PulseOrder
