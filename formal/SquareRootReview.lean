import Mathlib

namespace Physmatoscopeia

noncomputable def defect (k f : ℝ) : ℝ := f * (1-f) / (2*k+1)

theorem discrepancy (k f : ℝ) (hk : 0 ≤ k) :
    f - ((k+f)^2-k^2)/(2*k+1) = defect k f := by
  have h : 2*k+1 ≠ 0 := by linarith
  unfold defect
  field_simp
  <;> ring

theorem reflection (k f : ℝ) : defect k (1-f) = defect k f := by
  unfold defect
  ring

theorem bounds (k f : ℝ) (hk : 0 ≤ k) (hf : 0 ≤ f) (hf1 : f ≤ 1) :
    0 ≤ defect k f ∧ defect k f ≤ 1/(4*(2*k+1)) := by
  have h : 0 < 2*k+1 := by linarith
  unfold defect
  constructor
  · exact div_nonneg (mul_nonneg hf (by linarith)) h.le
  · rw [show 1/(4*(2*k+1)) = (1/4)/(2*k+1) by rw [mul_comm (4 : ℝ), div_mul_eq_div_div]; ring]
    apply (div_le_div_iff_of_pos_right h).2
    nlinarith [sq_nonneg (f-1/2)]

theorem sharp (k : ℝ) : defect k (1/2) = 1/(4*(2*k+1)) := by
  unfold defect
  rw [show (1/2 : ℝ) * (1-1/2) = 1/4 by norm_num, mul_comm (4 : ℝ), div_mul_eq_div_div]
  ring

theorem anchors (k : ℝ) : defect k 0 = 0 ∧ defect k 1 = 0 := by
  simp [defect]

theorem reverse (k f : ℝ) (hk : 0 ≤ k) :
    ((k+f)^2-k^2)/(2*k+1) + defect k f = f := by
  linarith [discrepancy k f hk]

end Physmatoscopeia

#print axioms Physmatoscopeia.discrepancy
#print axioms Physmatoscopeia.reflection
#print axioms Physmatoscopeia.bounds
#print axioms Physmatoscopeia.sharp
#print axioms Physmatoscopeia.anchors
#print axioms Physmatoscopeia.reverse
