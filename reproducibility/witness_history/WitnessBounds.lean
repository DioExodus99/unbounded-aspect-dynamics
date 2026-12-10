import UADSphericalDNE

namespace UAD.WitnessHistory

/-- Given two equally likely name-swapped histories with opposite correct answers
for one witness, any probability u of guessing right has half accuracy. -/
theorem erased_twin (u : ℝ) : (u + (1-u))/2 = 1/2 := by ring

/-- A proportion d of named items are on opposite-answer twins; same-answer
items have accuracy h at most one. This yields the mixed sample upper bound. -/
theorem mixed_ceiling (d h : ℝ) (hd : d ≤ 1) (hh : h ≤ 1) :
    (1-d)*h + d/2 ≤ 1-d/2 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hd) (sub_nonneg.mpr hh)]

/-- With two fair independent name assignments, agreement means the same
witness attended twice in the right-left-right example. Given the first
assignment, guesses u and v on its two branches still give half accuracy. -/
theorem one_query_parity (u v : ℝ) : (u + (1-u) + (1-v) + v)/4 = 1/2 := by ring

/-- When both answers are available, equality of two witness labels decides agreement. -/
theorem two_query_parity (a b : Bool) :
    ((a && b) || (!a && !b)) = (a == b) := by
  cases a <;> cases b <;> rfl

end UAD.WitnessHistory

#print axioms UAD.WitnessHistory.erased_twin
#print axioms UAD.WitnessHistory.mixed_ceiling
#print axioms UAD.WitnessHistory.one_query_parity
#print axioms UAD.WitnessHistory.two_query_parity
