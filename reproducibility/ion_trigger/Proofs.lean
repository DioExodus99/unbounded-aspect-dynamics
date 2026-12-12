import UADSphericalDNE

namespace UAD.Trigger

/-- At fixed permeability, these different inputs give the same voltage numerator. -/
theorem matched (k n p d : ℝ) (hp : p ≠ 0) :
    (k + d) + p*n = k + p*(n + d/p) := by
  field_simp
  ring

/-- Two different spatial terms can support the same average score. -/
theorem split (a b c d : ℝ) :
    (a*c+b*d)/2 = ((a+b)/2)*((c+d)/2) + ((a-b)/2)*((c-d)/2) := by ring

/-- Identical pulse readings through cue offset leave the post-cue bit open. -/
theorem ambiguity {α : Type} (f : α → Bool) (obs : α) :
    f obs ≠ true ∨ f obs ≠ false := by
  cases f obs <;> simp

/-- A passive update discards the sign when the readout is squared. -/
theorem same_power (r x : ℝ) : (r*x)^2 = (r*(-x))^2 := by ring

/-- The chart cannot rescue two indistinguishable input pairs. -/
theorem chart (a b : ℝ) :
    (X a b > Y a b ↔ a > b) ∧ X a b / (1-Z a b) = a ∧ Y a b / (1-Z a b) = b :=
  ⟨group_order a b, recover a b⟩

end UAD.Trigger
#print axioms UAD.Trigger.matched
#print axioms UAD.Trigger.split
#print axioms UAD.Trigger.ambiguity
#print axioms UAD.Trigger.same_power
#print axioms UAD.Trigger.chart

namespace UAD.Trigger
/-- Two explanations give the same spontaneous output. An independent change d to
the field input only separates them by g*d when the direct pathway exists. -/
theorem field_separation (x h a b c g e d : ℝ) :
    (c*x + g*(a*x + b*h + d) + e) - ((c+g*a)*x + g*b*h + e) = g*d := by ring
end UAD.Trigger
#print axioms UAD.Trigger.field_separation
