import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! Exact chart for direct, scaled UAD readings. Coordinates and inequalities
are over the reals. The north pole is excluded from the inverse chart. -/
namespace UAD

noncomputable section

def denom (a b : ℝ) : ℝ := 1 + a ^ 2 + b ^ 2
def X (a b : ℝ) : ℝ := 2 * a / denom a b
def Y (a b : ℝ) : ℝ := 2 * b / denom a b
def Z (a b : ℝ) : ℝ := (a ^ 2 + b ^ 2 - 1) / denom a b

theorem denom_pos (a b : ℝ) : 0 < denom a b := by
  unfold denom
  positivity

theorem unit_sphere (a b : ℝ) : X a b ^ 2 + Y a b ^ 2 + Z a b ^ 2 = 1 := by
  have hd := ne_of_gt (denom_pos a b)
  unfold X Y Z
  field_simp [hd]
  unfold denom
  ring

theorem scale (a b : ℝ) : 1 - Z a b = 2 / denom a b := by
  have hd := ne_of_gt (denom_pos a b)
  unfold Z
  field_simp [hd]
  unfold denom
  ring

theorem below_north (a b : ℝ) : Z a b < 1 := by
  have hp : 0 < 2 / denom a b := div_pos (by norm_num) (denom_pos a b)
  linarith [scale a b]

theorem binding (a b : ℝ) :
    X a b = (1 - Z a b) * a ∧ Y a b = (1 - Z a b) * b := by
  rw [scale]
  unfold X Y
  constructor <;> ring

theorem recover (a b : ℝ) :
    X a b / (1 - Z a b) = a ∧ Y a b / (1 - Z a b) = b := by
  have hn : 1 - Z a b ≠ 0 := ne_of_gt (sub_pos.mpr (below_north a b))
  obtain ⟨hx, hy⟩ := binding a b
  constructor
  · apply (div_eq_iff hn).2
    rw [hx, mul_comm]
  · apply (div_eq_iff hn).2
    rw [hy, mul_comm]

theorem constant_second (a b k : ℝ) :
    Y a b + k * Z a b = k ↔ b = k := by
  have h := (binding a b).2
  have hn : 1 - Z a b ≠ 0 := ne_of_gt (sub_pos.mpr (below_north a b))
  constructor
  · intro eqn
    have zero : (1 - Z a b) * (b - k) = 0 := by nlinarith [h, eqn]
    exact sub_eq_zero.mp ((mul_eq_zero.mp zero).resolve_left hn)
  · rintro rfl
    nlinarith [h]

theorem group_order (a b : ℝ) : X a b > Y a b ↔ a > b := by
  unfold X Y
  change (2 * b / denom a b < 2 * a / denom a b) ↔ b < a
  rw [div_lt_div_iff_of_pos_right (denom_pos a b)]
  constructor <;> intro h <;> linarith

theorem injective_readings (a b c d : ℝ)
    (hx : X a b = X c d) (hy : Y a b = Y c d) (hz : Z a b = Z c d) :
    a = c ∧ b = d := by
  obtain ⟨ha, hb⟩ := recover a b
  rw [hx, hz] at ha
  rw [hy, hz] at hb
  exact ⟨ha.symm.trans (recover c d).1, hb.symm.trans (recover c d).2⟩

/-! For binary events with marginal readings a and b, t is the unknown
joint frequency of (true,true). The other three cells then follow. -/
def feasible (a b t : ℝ) : Prop :=
  0 ≤ t ∧ 0 ≤ a - t ∧ 0 ≤ b - t ∧ 0 ≤ 1 - a - b + t

theorem joint_bounds (a b t : ℝ) :
    feasible a b t ↔ max 0 (a + b - 1) ≤ t ∧ t ≤ min a b := by
  unfold feasible
  rw [max_le_iff, le_min_iff]
  constructor
  · rintro ⟨ht, ha, hb, hab⟩
    exact ⟨⟨ht, by linarith⟩, ⟨by linarith, by linarith⟩⟩
  · rintro ⟨⟨ht, hab⟩, ha, hb⟩
    exact ⟨ht, by linarith, by linarith, by linarith⟩

theorem joint_margins (a b t : ℝ) :
    t + (a - t) = a ∧ t + (b - t) = b ∧
    t + (a - t) + (b - t) + (1 - a - b + t) = 1 := by
  constructor
  · ring
  constructor <;> ring

theorem opposite_dependence_same_readings :
    feasible (1/2) (1/2) 0 ∧ feasible (1/2) (1/2) (1/2) ∧
    (0:ℝ) - (1/2)*(1/2) < 0 ∧ (0:ℝ) < (1/2) - (1/2)*(1/2) := by
  norm_num [feasible]

/-! The squared chord length between two encoded tastings is the squared
distance in the plane times a factor depending on both original readings. -/
theorem chord_distance_sq (a b c d : ℝ) :
    (X a b - X c d)^2 + (Y a b - Y c d)^2 + (Z a b - Z c d)^2 =
      4 * ((a-c)^2 + (b-d)^2) / (denom a b * denom c d) := by
  have h₁ := ne_of_gt (denom_pos a b)
  have h₂ := ne_of_gt (denom_pos c d)
  unfold X Y Z
  field_simp [h₁, h₂]
  unfold denom
  ring

/-! Three within-recipe cue contrasts use only two free differences. -/
theorem cue_contrast_closure (regular reduced plain : ℝ) :
    (regular - plain) - (reduced - plain) = regular - reduced := by ring

/-! Paired binary reports. Subtract agreement under all distinct-person
pairings from the observed same-person agreement. The gain is twice the
two-by-two determinant divided by n(n-1). This requires joint counts. -/
theorem distinct_pair_agreement (a b c d n : ℝ)
    (hn : n = a+b+c+d) (hzero : n ≠ 0) (hone : n-1 ≠ 0) :
    (a+d)/n - (((a+b)*(a+c)+(c+d)*(b+d))-(a+d))/(n*(n-1)) =
      2*(a*d-b*c)/(n*(n-1)) := by
  field_simp [hzero, hone]
  rw [hn]
  ring

end
end UAD
