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


namespace Physmatoscopeia
theorem A1 (k : ℝ) : (k+1)^2-k^2=2*k+1 := by ring
noncomputable def rootDefect (k r : ℝ) := Real.sqrt (k^2+r)-k-r/(2*k+1)
theorem A2 (k r : ℝ) : rootDefect k r = Real.sqrt (k^2+r)-k-r/(2*k+1) := rfl
theorem A3 (k r : ℝ) (hk : 1 ≤ k) (hr : 0 ≤ r) (hr' : r ≤ 2*k) :
    k+r/(2*k+1) ≤ Real.sqrt (k^2+r) := by
  have hk0 : 0 ≤ k := by linarith
  have h : 0 < 2*k+1 := by linarith
  have hs := Real.sq_sqrt (show 0 ≤ k^2+r by positivity)
  have hl := Real.sqrt_le_sqrt (show k^2 ≤ k^2+r by linarith)
  rw [Real.sqrt_sq hk0] at hl
  have hu := Real.sqrt_le_sqrt (show k^2+r ≤ (k+1)^2 by nlinarith)
  rw [Real.sqrt_sq (show 0 ≤ k+1 by linarith)] at hu
  have hf : 0 ≤ Real.sqrt (k^2+r)-k := by linarith
  have hf1 : Real.sqrt (k^2+r)-k ≤ 1 := by linarith
  have he : (k+(Real.sqrt (k^2+r)-k))^2-k^2=r := by nlinarith
  have hb := (bounds k (Real.sqrt (k^2+r)-k) hk0 hf hf1).1
  have hd := discrepancy k (Real.sqrt (k^2+r)-k) hk0
  rw [he] at hd
  linarith
theorem A4 (k r : ℝ) (hk : 1 ≤ k) (hr : 0 ≤ r) :
    Real.sqrt (k^2+r) ≤ k+r/(2*k) := by
  have hk0 : 0 ≤ k := by linarith
  have h : 0 < 2*k := by linarith
  have hs := Real.sq_sqrt (show 0 ≤ k^2+r by positivity)
  have hh : (Real.sqrt (k^2+r)-k)*(2*k) ≤ r := by
    nlinarith [sq_nonneg (Real.sqrt (k^2+r)-k)]
  have := (le_div_iff₀ h).2 hh
  linarith
theorem A5 (k r : ℝ) (hk : 1 ≤ k) (hr : 0 ≤ r) (hr' : r ≤ 2*k) :
    0 ≤ rootDefect k r ∧ rootDefect k r ≤ r/(2*k*(2*k+1)) := by
  have h1 : 2*k ≠ 0 := by linarith
  have h2 : 2*k+1 ≠ 0 := by linarith
  have he : r/(2*k)-r/(2*k+1)=r/(2*k*(2*k+1)) := by
    field_simp
    <;> ring
  unfold rootDefect
  constructor
  · linarith [A3 k r hk hr hr']
  · linarith [A4 k r hk hr]
theorem A6 : (1:ℝ)+2/3 ≤ Real.sqrt 3 ∧ Real.sqrt 3 ≤ 1+2/2 := by
  constructor
  · convert A3 1 2 (by norm_num) (by norm_num) (by norm_num) using 1 <;> norm_num
  · convert A4 1 2 (by norm_num) (by norm_num) using 1 <;> norm_num
theorem A7 : (3:ℝ)+1/7 ≤ Real.sqrt 10 ∧ Real.sqrt 10 ≤ 3+1/6 := by
  constructor
  · convert A3 3 1 (by norm_num) (by norm_num) (by norm_num) using 1 <;> norm_num
  · convert A4 3 1 (by norm_num) (by norm_num) using 1 <;> norm_num
theorem A8 : (3:ℝ)+2/7 ≤ Real.sqrt 11 ∧ Real.sqrt 11 ≤ 3+2/6 := by
  constructor
  · convert A3 3 2 (by norm_num) (by norm_num) (by norm_num) using 1 <;> norm_num
  · convert A4 3 2 (by norm_num) (by norm_num) using 1 <;> norm_num
end Physmatoscopeia
#print axioms Physmatoscopeia.A1
#print axioms Physmatoscopeia.A2
#print axioms Physmatoscopeia.A3
#print axioms Physmatoscopeia.A4
#print axioms Physmatoscopeia.A5
#print axioms Physmatoscopeia.A6
#print axioms Physmatoscopeia.A7
#print axioms Physmatoscopeia.A8
