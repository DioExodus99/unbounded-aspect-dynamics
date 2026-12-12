import UADSphericalDNE

namespace UAD.Rating

noncomputable section

def net : List ℝ → ℝ
  | [] => 0
  | d :: ds => d + net ds

def squares : List ℝ → ℝ
  | [] => 0
  | d :: ds => d^2 + squares ds

def npos : List ℝ → ℕ
  | [] => 0
  | d :: ds => (if 0 < d then 1 else 0) + npos ds

theorem term_sum (ds : List ℝ) (s q : ℝ) (hs : 0 < s) (hq : 0 < q) :
    2*s*q*net ds ≤ s^2*squares ds + (npos ds : ℝ)*q^2 := by
  induction ds with
  | nil => simp [net,squares,npos]
  | cons d ds ih =>
    simp only [net,squares,npos,Nat.cast_add]
    by_cases h : 0 < d
    · rw [if_pos h,Nat.cast_one]
      nlinarith [sq_nonneg (s*d-q)]
    · rw [if_neg h,Nat.cast_zero]
      have hd := mul_nonpos_of_nonneg_of_nonpos (show 0 ≤ 2*s*q by positivity) (le_of_not_gt h)
      nlinarith [sq_nonneg (s*d)]

theorem count (ds : List ℝ) (hs : 0 < net ds) (hq : 0 < squares ds) :
    (net ds)^2 ≤ (npos ds : ℝ)*squares ds := by
  have h := term_sum ds (net ds) (squares ds) hs hq
  apply le_of_mul_le_mul_right _ hq
  nlinarith

/-- Squared paired t is 9 S²/(10 Q-S²) at n=10. Assume the denominator is
positive and cross-multiply the lower limit from the printed statistic. -/
theorem lower (ds : List ℝ) (hs : 0 < net ds) (hq : 0 < squares ds)
    (r : ℝ) (hr : 0 ≤ r)
    (ht : r*(10*squares ds-(net ds)^2) ≤ 9*(net ds)^2) :
    10*r ≤ (9+r)*(npos ds : ℝ) := by
  have h := mul_le_mul_of_nonneg_left (count ds hs hq) (show 0 ≤ 9+r by linarith)
  apply le_of_mul_le_mul_right _ hq
  nlinarith

theorem six (a b joint : ℕ)
    (ha : 10*(6.45:ℝ)^2 ≤ (9+6.45^2)*(a:ℝ))
    (hb : 10*(3.85:ℝ)^2 ≤ (9+3.85^2)*(b:ℝ))
    (union : a+b ≤ 10+joint) : 6 ≤ joint := by
  have h₁ : 9 ≤ a := by
    by_contra hn
    have hh : (a:ℝ) ≤ 8 := by exact_mod_cast (show a ≤ 8 by omega)
    linarith
  have h₂ : 7 ≤ b := by
    by_contra hn
    have hh : (b:ℝ) ≤ 6 := by exact_mod_cast (show b ≤ 6 by omega)
    linarith
  omega

end
end UAD.Rating
#print axioms UAD.Rating.count
#print axioms UAD.Rating.lower
#print axioms UAD.Rating.six
