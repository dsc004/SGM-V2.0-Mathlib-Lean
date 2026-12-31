import Mathlib
import Mathlib.NumberTheory.LSeries.HurwitzZetaValues

/-!
# Zeta factor identity: formalisation boundary

The Hurwitz-zeta special-value theorem below is an application of the exact
Mathlib theorem at the repository's pinned revision. No independent proof of
that analytic result is claimed.

The factor expression is recorded separately. A proof that a separately
defined Dirichlet series or arithmetic construction equals this expression
remains a distinct obligation.
-/

namespace SGMFormal

/-- Hurwitz zeta at a strictly negative integer, expressed by its
Bernoulli-polynomial special value. The range restriction is inherited
from Mathlib's theorem. -/
theorem hurwitzZeta_neg_nat_bernoulli
    {k : ℕ} {x : ℝ} (hk : k ≠ 0) (hx : x ∈ Set.Icc 0 1) :
    HurwitzZeta.hurwitzZeta x (-(k : ℂ)) =
      -(1 : ℂ) / (k + 1) *
        ((Polynomial.bernoulli (k + 1)).map (algebraMap ℚ ℂ)).eval (x : ℂ) := by
  simpa using HurwitzZeta.hurwitzZeta_neg_nat hk hx

/-- Proposed right-hand side of the factor identity. -/
noncomputable def phiFactor (s : ℂ) : ℂ :=
  (Complex.exp (s * Real.log 2) - 2) *
  (Complex.exp (s * Real.log 3) - 1) *
  riemannZeta s

/-- Definitional bookkeeping only; this does not identify an independently
defined series with the proposed factor expression. -/
theorem phiFactor_definition (s : ℂ) :
    phiFactor s =
      (Complex.exp (s * Real.log 2) - 2) *
      (Complex.exp (s * Real.log 3) - 1) *
      riemannZeta s := rfl

#print axioms SGMFormal.hurwitzZeta_neg_nat_bernoulli
#print axioms SGMFormal.phiFactor_definition

end SGMFormal
