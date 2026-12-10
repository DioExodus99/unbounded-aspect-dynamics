import UADSphericalDNE

/-! Two measured diagonal cells, two unobserved crossed cells, all rates over the reals. -/
namespace UAD.CrossedSchedules

noncomputable section

/-- A salt/A background and B salt/B background are observed at rates a and b.
The missing B salt/A background and A salt/B background rates are x and y. -/
def contrast (a b x y : ℝ) : ℝ := ((x - a) + (b - y)) / 2

theorem completion_bounds (a b x y : ℝ) (hx : 0 ≤ x ∧ x ≤ 1) (hy : 0 ≤ y ∧ y ≤ 1) :
    (b - a - 1) / 2 ≤ contrast a b x y ∧ contrast a b x y ≤ (b - a + 1) / 2 := by
  rcases hx with ⟨hx0, hx1⟩
  rcases hy with ⟨hy0, hy1⟩
  unfold contrast
  constructor <;> linarith

theorem endpoints_attained (a b : ℝ) :
    contrast a b 0 1 = (b - a - 1) / 2 ∧ contrast a b 1 0 = (b - a + 1) / 2 := by
  unfold contrast
  constructor <;> ring

theorem every_completion_value (a b v : ℝ)
    (hv : (b - a - 1) / 2 ≤ v ∧ v ≤ (b - a + 1) / 2) :
    ∃ x y : ℝ, (0 ≤ x ∧ x ≤ 1) ∧ (0 ≤ y ∧ y ≤ 1) ∧ contrast a b x y = v := by
  rcases hv with ⟨hlo, hhi⟩
  let x := v - (b - a - 1) / 2
  refine ⟨x, 1 - x, ⟨?_, ?_⟩, ⟨?_, ?_⟩, ?_⟩
  · dsimp [x]; linarith
  · dsimp [x]; linarith
  · dsimp [x]; linarith
  · dsimp [x]; linarith
  · unfold contrast
    dsimp [x]
    ring

end
end UAD.CrossedSchedules

#print axioms UAD.CrossedSchedules.completion_bounds
#print axioms UAD.CrossedSchedules.endpoints_attained
#print axioms UAD.CrossedSchedules.every_completion_value
