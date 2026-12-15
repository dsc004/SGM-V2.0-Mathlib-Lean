import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

/- Private review. Only the displayed statements are formal claims.
   DAVS numbers follow the reviewer document. No new physical law is assumed. -/
namespace SGM
def dual (z c : ℝ) : ℝ := 2*z-c

-- (1.1b), (1.1c), (1.2) and signed (1.2a).
theorem dual_involution (z c : ℝ) : dual z (dual z c) = c := by
  unfold dual
  ring

theorem fixed_point (z c : ℝ) : dual z c = c ↔ c = z := by
  unfold dual
  constructor <;> intro h <;> linarith

theorem midpoint (z c : ℝ) : (c + dual z c)/2 = z := by
  unfold dual
  ring

theorem separation (z v : ℝ) : (z + v) - (z - v) = 2*v := by ring

-- (2.2) and (2.2b), both coordinates at the same centre.
theorem fixed_add (z a b : ℝ) :
    ((z+a)+(z+b)-z,(z-a)+(z-b)-z) = (z+(a+b),z-(a+b)) := by
  apply Prod.ext <;> dsimp <;> ring

theorem fixed_sub (z a b : ℝ) :
    ((z+a)-(z+b)+z,(z-a)-(z-b)+z) = (z+(a-b),z-(a-b)) := by
  apply Prod.ext <;> dsimp <;> ring

-- (2.4a) only the algebraic sign step, conditional on the interaction sign.
theorem flow_sign (v phi : ℝ) (h : phi ≤ 0) : 2*v*(v*phi) ≤ 0 := by
  have hp : 0 ≤ 2*v^2 := by nlinarith [sq_nonneg v]
  have hs := mul_nonpos_of_nonneg_of_nonpos hp h
  nlinarith

-- Normalization with the preview denominator condition.
theorem normalized (a b : ℝ) (h : a+b ≠ 0) : a/(a+b) + b/(a+b) = 1 := by
  rw [← add_div, div_self h]

-- (3.3b,c), Gram identity. No claim about global reconstruction.
theorem face_gram (a b c u v w : ℝ) :
    (b*w-c*v)^2+(c*u-a*w)^2+(a*v-b*u)^2 =
    (a^2+b^2+c^2)*(u^2+v^2+w^2)-(a*u+b*v+c*w)^2 := by ring

-- RH.09 implication only. Existence, positivity of W and the zero map remain open.
theorem product_offset (v : ℝ) : (1/2+v)*(1/2-v) = 1/4-v^2 := by ring

theorem conditional_rigidity (v W : ℝ) (positive : 0 < W)
    (vanish : v^2*W = 0) : v = 0 := by
  have h := (mul_eq_zero.mp vanish).resolve_right (ne_of_gt positive)
  exact (sq_eq_zero_iff.mp h)

-- CUMS integer occurrence arithmetic. The absence bit is separate.
theorem counts (p l a : ℤ) :
    (p+l+a)+(p-l) = 2*p+a ∧ (p+l+a)-(p-l) = 2*l+a := by
  constructor <;> ring

theorem absent_vs_cancelled :
    ((0:ℤ)-0 = 1-1) ∧ ((0:ℤ)+0+1 ≠ 1+1+0) := by decide

-- Historical numerical partitions only.
theorem partition : (1:ℚ)/6 + 5/6 = 1 := by norm_num
theorem remainder : (1:ℚ)/10 + 1/10 - 1/6 = 1/30 := by norm_num

-- PC-R4/R6 algebra, in the stated pre-extinction domain.
theorem sphere_control (t : ℝ) (ht : t < 1/4) :
    6/(1-4*t)*(1-4*t) = 6 := by
  exact div_mul_cancel₀ _ (by linarith)

-- YM finite counterfamily, §Numerical and Spectral Controls.
theorem finite_gap (n : ℝ) (h : 0 < n) :
    0 < (1/n) - (-1/n) := by
  have hp := one_div_pos.mpr h
  rw [neg_div]
  linarith

end SGM
#print axioms SGM.dual_involution
#print axioms SGM.fixed_point
#print axioms SGM.midpoint
#print axioms SGM.separation
#print axioms SGM.fixed_add
#print axioms SGM.fixed_sub
#print axioms SGM.flow_sign
#print axioms SGM.normalized
#print axioms SGM.face_gram
#print axioms SGM.product_offset
#print axioms SGM.conditional_rigidity
#print axioms SGM.counts
#print axioms SGM.absent_vs_cancelled
#print axioms SGM.partition
#print axioms SGM.remainder
#print axioms SGM.sphere_control
#print axioms SGM.finite_gap
