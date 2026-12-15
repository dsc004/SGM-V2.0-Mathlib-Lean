import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace Controls

-- RRDG (3.4a), oriented displacement and three positional determinants.
def J (x y u v : ℝ) := x*v-y*u
theorem displacement (a b c d e f : ℝ) :
    J (c-a) (d-b) (e-c) (f-d) = J a b c d + J c d e f - J a b e f := by
  unfold J
  ring

-- Hodge (3.3b), component orthogonal to a unit normal after projection.
theorem normal_removed (x y z a b c : ℝ) (unit : a*a+b*b+c*c=1) :
    let t := x*a+y*b+z*c
    (x-t*a)*a+(y-t*b)*b+(z-t*c)*c=0 := by
  dsimp
  calc
    _ = (x*a+y*b+z*c)*(1-(a*a+b*b+c*c)) := by ring
    _ = 0 := by rw [unit]; ring

-- D5 paragraph 162. These are algebraic hypotheses, not a rank computation.
theorem prime_square (a b p t : ℝ) (sum : a+b=t) (prod : a*b=p) :
    a^2+b^2=t^2-2*p := by rw [← sum,← prod]; ring

-- D13 paragraph 162. The enumeration bound is an explicit hypothesis.
theorem threshold (z : ℚ) (gap : z ≤ 1/2 ∨ 1 ≤ z) :
    (3/4 ≤ z ↔ 1 ≤ z) := by
  rcases gap with h | h <;> constructor <;> intro k <;> linarith

-- D13 paragraph 165, using equality of the Boolean variables.
theorem incompatible (x y z : Bool) (h : x=y) (k : y=z) (l : x≠z) : False :=
  l (h.trans k)

-- D12 paragraph 164. A single-axis velocity has collinear increments.
theorem collinear_shear (a b c : ℝ) :
    J (b-a) 0 (c-b) 0 = 0 := by unfold J; ring

-- Scaled family from D20 paragraph 165. Quantitative counterexample for every
-- proposed positive real lower bound using a real scale parameter.
theorem arbitrarily_small (d : ℝ) (h : 0 < d) :
    ∃ n : ℝ, 0 < n ∧ 2/n < d := by
  refine ⟨4/d, div_pos (by norm_num) h, ?_⟩
  rw [div_div_eq_mul_div]
  linarith
end Controls
#print axioms Controls.displacement
#print axioms Controls.normal_removed
#print axioms Controls.prime_square
#print axioms Controls.threshold
#print axioms Controls.incompatible
#print axioms Controls.collinear_shear
#print axioms Controls.arbitrarily_small
