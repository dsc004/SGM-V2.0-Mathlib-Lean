import Mathlib.Data.Rat.Basic
import Mathlib.Tactic

/-!
# SGM-L completion ledger: exact 1/63 anchor

This file records only algebraic statements proved from the displayed
hypotheses. It does not certify a global Navier–Stokes result, a
Newtonian-gravity model, or a Langlands/RH theorem.

The square-root bridge below is conditional on the stated parameter
correspondence s = 4*K. No physical interpretation of K is assumed.
-/

namespace SGMCompletion

/-- The normalized remainder used in the archived derivation. -/
def remainder (n : ℚ) : ℚ := 2 / (n + 2)

theorem remainder_at_124 : remainder 124 = 1 / 63 := by
  norm_num [remainder]

theorem remainder_one_sixth_iff (n : ℚ) (hn : n + 2 ≠ 0) :
    remainder n = 1 / 6 ↔ n = 10 := by
  unfold remainder
  constructor
  · intro h
    have h' := (div_eq_iff hn).mp h
    linarith
  · intro h
    subst n
    norm_num

theorem remainder_one_sixtythird_iff (n : ℚ) (hn : n + 2 ≠ 0) :
    remainder n = 1 / 63 ↔ n = 124 := by
  unfold remainder
  constructor
  · intro h
    have h' := (div_eq_iff hn).mp h
    linarith
  · intro h
    subst n
    norm_num

/-- Algebraic reconstruction of the square-root anchor defect.
    h is the shell width, f the fractional square-root part, and δ
    the difference between f and the normalized remainder r/h. -/
theorem defect_reverse (f h δ : ℚ) (hh : h ≠ 0)
    (hdef : h * δ = f * (1 - f)) :
    δ = f * (1 - f) / h := by
  apply (eq_div_iff hh).2
  linarith

/-- The shell-width reciprocal equals the normalized remainder
    at s = 4*K. -/
theorem shell_remainder_bridge (K : ℚ) (hK : 2 * K + 1 ≠ 0) :
    remainder (4 * K) = 1 / (2 * K + 1) := by
  unfold remainder
  have hden : 4 * K + 2 = 2 * (2 * K + 1) := by ring
  rw [hden]
  field_simp
  <;> ring

/-- At K = 31, the shell denominator is exactly 63. -/
theorem shell_31_anchor :
    (2 * (31 : ℚ) + 1) = 63 ∧ remainder (4 * 31) = 1 / 63 := by
  constructor
  · norm_num
  · norm_num [remainder]

/-- The six-digit repeating decimal is an exact rational identity. -/
theorem repetend_015873 :
    (15873 : ℚ) / 999999 = 1 / 63 := by
  norm_num

/-- Exact root reconstruction for the normalized remainder equation. -/
theorem exact_root_1_63 (n : ℚ) (hn : n + 2 ≠ 0) :
    remainder n = 1 / 63 ↔ n = 124 :=
  remainder_one_sixtythird_iff n hn

end SGMCompletion

#print axioms SGMCompletion.remainder_at_124
#print axioms SGMCompletion.remainder_one_sixth_iff
#print axioms SGMCompletion.remainder_one_sixtythird_iff
#print axioms SGMCompletion.defect_reverse
#print axioms SGMCompletion.shell_remainder_bridge
#print axioms SGMCompletion.shell_31_anchor
#print axioms SGMCompletion.repetend_015873
#print axioms SGMCompletion.exact_root_1_63
