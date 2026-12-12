import UADSphericalDNE

namespace UAD.ControlDesign

/-- u = sqrt(r t), v = sqrt((1-r)(1-t)), c = content affinity. -/
theorem split (u v c : ℝ) :
    1 - (u*c+v) = (1-(u+v)) + u*(1-c) := by ring

theorem same_rate (r c : ℝ) :
    1 - (r*c+(1-r)) = r*(1-c) := by ring

theorem extend (previous next : ℝ) :
    1 - previous*next = (1-previous) + previous*(1-next) := by ring

/-- Squared norms of two scaled coordinate blocks. -/
theorem blend (l a b : ℝ) (ha : a = 1) (hb : b = 1) :
    (1-l)*a + l*b = 1 := by rw [ha, hb]; ring

/-- Swap availability under fixed conditional scores. A raw gap may invert. -/
theorem reversal (r t a b : ℝ) (h : r*a > t*b) (k : t*a < r*b) :
    r*a - t*b > 0 ∧ t*a - r*b < 0 :=
  ⟨sub_pos.mpr h, sub_neg.mpr k⟩

/-- Under an equal prior on a reversal of response availability for an entire
case, the two report-mask likelihoods have a common mean. -/
theorem mixture (p q u v : ℝ) :
    (p*u + q*u)/2 - (q*v + p*v)/2 = ((p+q)/2)*(u-v) := by ring

theorem mixture_order (p q u v : ℝ) (hp : 0 < p + q) :
    (p*u + q*u)/2 > (q*v + p*v)/2 ↔ u > v := by
  change (q*v + p*v)/2 < (p*u + q*u)/2 ↔ v < u
  rw [← sub_pos, mixture, mul_pos_iff_of_pos_left (half_pos hp), sub_pos]

theorem direct (a b : ℝ) :
    X a b ^ 2 + Y a b ^ 2 + Z a b ^ 2 = 1 ∧
    (X a b > Y a b ↔ a > b) ∧ X a b / (1-Z a b) = a ∧ Y a b / (1-Z a b) = b :=
  ⟨unit_sphere a b, group_order a b, recover a b⟩
end UAD.ControlDesign
#print axioms UAD.ControlDesign.split
#print axioms UAD.ControlDesign.same_rate
#print axioms UAD.ControlDesign.extend
#print axioms UAD.ControlDesign.blend
#print axioms UAD.ControlDesign.reversal
#print axioms UAD.ControlDesign.mixture
#print axioms UAD.ControlDesign.mixture_order
#print axioms UAD.ControlDesign.direct
