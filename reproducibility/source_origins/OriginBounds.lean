import UADSphericalDNE

namespace UAD.SourceOrigins

-- Both witnesses have marginal accuracy a.
theorem joint_table (a t : ℝ) (ht : 0 ≤ t) (hlo : 2*a-1 ≤ t) (hhi : t ≤ a) :
    0 ≤ t ∧ 0 ≤ a-t ∧ 0 ≤ 1-2*a+t ∧ t+(a-t)=a ∧
    t+(a-t)+(a-t)+(1-2*a+t)=1 := by
  constructor
  · exact ht
  · constructor
    · linarith
    · constructor
      · linarith
      · constructor <;> ring

-- Compare posterior probabilities by comparing unnormalized masses for each side.
theorem copy_switch (c : ℝ) :
    ((1-c)*(3/4:ℝ)^2+c*(3/4))*(1-(5/6:ℝ)) >
    ((1-c)*(1-(3/4:ℝ))^2+c*(1-(3/4:ℝ)))*(5/6) ↔ c < 1/3 := by
  constructor <;> intro h <;> ring_nf at * <;> linarith

theorem joint_switch (t : ℝ) :
    t*(1-(5/6:ℝ)) > (1-2*(3/4:ℝ)+t)*(5/6) ↔ t < 5/8 := by
  constructor <;> intro h <;> linarith

theorem posterior_cross_difference (a b s t : ℝ) :
    s*(1-b)*(t*(1-b)+(1-2*a+t)*b) - t*(1-b)*(s*(1-b)+(1-2*a+s)*b) =
    (t-s)*b*(1-b)*(2*a-1) := by ring

#print axioms joint_table
#print axioms copy_switch
#print axioms joint_switch
#print axioms posterior_cross_difference
end UAD.SourceOrigins
