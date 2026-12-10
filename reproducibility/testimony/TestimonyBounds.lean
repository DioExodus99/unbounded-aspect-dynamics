import UADSphericalDNE

namespace UAD.Testimony

/-- On a record where the rival always gives one answer, d is the probability
that the access-aware source gives the opposite answer. With equal priors the
MAP rule guesses the rival on a match and the access-aware source otherwise. -/
theorem accuracy_on_record (d : ℝ) : (1:ℝ)/2 + d/2 = (1+d)/2 := by ring

/-- Revealing an additional binary flag divides a record into two groups. If the
rival answer was already fixed, the same total disagreement gives the same accuracy. -/
theorem refine_known_rival (w a b : ℝ) :
    w*((1+a)/2) + (1-w)*((1+b)/2) = (1+(w*a+(1-w)*b))/2 := by ring

theorem gating (stamp trusted : Bool) :
    (stamp && trusted) = true ↔ stamp = true ∧ trusted = true := by
  cases stamp <;> cases trusted <;> decide

end UAD.Testimony
#print axioms UAD.Testimony.refine_known_rival
#print axioms UAD.Testimony.gating
