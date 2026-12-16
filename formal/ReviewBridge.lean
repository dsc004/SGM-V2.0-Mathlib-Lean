import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/- Supplemental RH.09 algebraic review bridge, 16 December 2026.
   Does not establish zeta-zero correspondence or RH. -/
namespace ReviewBridge

theorem rigidity_exact_boundary (v W : ℝ) :
    v^2 * W = 0 ↔ v = 0 ∨ W = 0 := by
  constructor
  · intro h
    rcases mul_eq_zero.mp h with hv | hw
    · exact Or.inl (sq_eq_zero_iff.mp hv)
    · exact Or.inr hw
  · intro h
    rcases h with hv | hw
    · simp [hv]
    · simp [hw]

theorem rigidity_nonzero_weight (v W : ℝ) (hw : W ≠ 0)
    (h : v^2 * W = 0) : v = 0 := by
  exact ((rigidity_exact_boundary v W).mp h).resolve_right hw

theorem rigidity_stability (v W m e : ℝ) (hm : 0 < m)
    (hW : m ≤ W) (he : v^2 * W ≤ e) : v^2 ≤ e / m := by
  apply (le_div_iff₀ hm).2
  calc
    v^2 * m ≤ v^2 * W := mul_le_mul_of_nonneg_left hW (sq_nonneg v)
    _ ≤ e := he

theorem vanishing_weight_counterexample :
    (1 : ℝ)^2 * 0 = 0 ∧ (1 : ℝ) ≠ 0 := by norm_num

end ReviewBridge
#print axioms ReviewBridge.rigidity_exact_boundary
#print axioms ReviewBridge.rigidity_nonzero_weight
#print axioms ReviewBridge.rigidity_stability
#print axioms ReviewBridge.vanishing_weight_counterexample
