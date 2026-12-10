import UADSphericalDNE

namespace UAD.ReportReplay

noncomputable section

/-- Each observable record contributes weight w and probability d of guessing fresh. -/
def mass : List (ℝ × ℝ) → ℝ
  | [] => 0
  | (w, _) :: rest => w + mass rest

def accuracy : List (ℝ × ℝ) → ℝ
  | [] => 0
  | (w, d) :: rest => (w*d + w*(1-d))/2 + accuracy rest

theorem equal_laws_weight (records : List (ℝ × ℝ)) :
    accuracy records = mass records / 2 := by
  induction records with
  | nil => simp [accuracy, mass]
  | cons head rest ih =>
    rcases head with ⟨w, d⟩
    simp only [accuracy, mass, ih]
    ring

/-- Any randomized decision rule applied to two equally likely sources with
the same normalized finite observable law has accuracy one half. -/
theorem equal_laws_accuracy (records : List (ℝ × ℝ)) (h : mass records = 1) :
    accuracy records = 1 / 2 := by rw [equal_laws_weight, h]

/-- Full-record, equal-prior classification under the frozen and input-indexed
comparisons. The finite likelihood calculation supplying the expressions is
documented in the report and checked numerically by a second enumerator. -/
def frozen (q s : ℝ) :=
  (1 + (1 - q) * 2 * s * (1 - s) + q * (s ^ 2 + (1 - s) ^ 2)) / 2

def indexed (q s : ℝ) := (1 + (1 - q) * 2 * s * (1 - s)) / 2

theorem switch_effects (q₀ q₁ s : ℝ) :
    frozen q₁ s - frozen q₀ s = (q₁ - q₀) * (2*s-1)^2 / 2 ∧
    indexed q₁ s - indexed q₀ s = -(q₁ - q₀) * s * (1-s) := by
  unfold frozen indexed
  constructor <;> ring

theorem accurate_lookup (q : ℝ) : indexed q 1 = 1 / 2 := by
  unfold indexed
  ring

end

end UAD.ReportReplay

#print axioms UAD.ReportReplay.equal_laws_accuracy
#print axioms UAD.ReportReplay.switch_effects
#print axioms UAD.ReportReplay.accurate_lookup
