import Mathlib

namespace Physmatoscopeia

noncomputable def defect (k f : ℝ) : ℝ := f * (1 - f) / (2 * k + 1)

/-- Centered form of the anchor defect. This identity exposes the
    reflection symmetry and the unique continuous maximum. -/
theorem defect_centered_identity (k f : ℝ) (hk : 0 ≤ k) :
    defect k f = (1 / 4 - (f - 1 / 2)^2) / (2 * k + 1) := by
  have hden : 2 * k + 1 ≠ 0 := by linarith
  unfold defect
  field_simp
  <;> ring

/-- The defect is strictly positive precisely in the interior
    of the unit fractional interval. -/
theorem defect_positive_interior (k f : ℝ)
    (hk : 0 ≤ k) (hf : 0 < f) (hf1 : f < 1) :
    0 < defect k f := by
  unfold defect
  apply div_pos
  · exact mul_pos hf (by linarith)
  · linarith

/-- Within the admissible interval, the defect vanishes exactly
    at the two anchor endpoints. -/
theorem defect_zero_iff_endpoint (k f : ℝ)
    (hk : 0 ≤ k) (hf : 0 ≤ f) (hf1 : f ≤ 1) :
    defect k f = 0 ↔ f = 0 ∨ f = 1 := by
  have hden : 2 * k + 1 ≠ 0 := by linarith
  unfold defect
  constructor
  · intro h
    have hp : f * (1 - f) = 0 := (div_eq_zero_iff hden).mp h
    rcases mul_eq_zero.mp hp with hleft | hright
    · exact Or.inl hleft
    · right
      linarith
  · rintro (hzero | hone)
    · simp [hzero]
    · simp [hone]

/-- The sharp continuous upper bound is attained only at
    the midpoint f = 1/2. -/
theorem defect_maximum_iff_midpoint (k f : ℝ)
    (hk : 0 ≤ k) (hf : 0 ≤ f) (hf1 : f ≤ 1) :
    defect k f = 1 / (4 * (2 * k + 1)) ↔ f = 1 / 2 := by
  have hden : 2 * k + 1 ≠ 0 := by linarith
  rw [defect_centered_identity k f hk]
  constructor
  · intro h
    have hs : (f - 1 / 2)^2 = 0 := by
      apply (div_left_inj' hden).mp
      · simpa [show 1 / (4 * (2 * k + 1)) =
          (1 / 4) / (2 * k + 1) by ring] using h
      · ring
    nlinarith [sq_nonneg (f - 1 / 2)]
  · intro h
    subst f
    norm_num

/-- For a fixed fractional phase, increasing the anchor parameter
    decreases the defect. -/
theorem defect_antitone_anchor (k₁ k₂ f : ℝ)
    (hk₁ : 0 ≤ k₁) (hkk : k₁ ≤ k₂)
    (hf : 0 ≤ f) (hf1 : f ≤ 1) :
    defect k₂ f ≤ defect k₁ f := by
  unfold defect
  have hnum : 0 ≤ f * (1 - f) := mul_nonneg hf (by linarith)
  have hden₁ : 0 < 2 * k₁ + 1 := by linarith
  have hden₂ : 0 < 2 * k₂ + 1 := by linarith
  exact (div_le_div_iff₀ hden₂ hden₁).2 (by nlinarith)

end Physmatoscopeia

#print axioms Physmatoscopeia.defect_centered_identity
#print axioms Physmatoscopeia.defect_positive_interior
#print axioms Physmatoscopeia.defect_zero_iff_endpoint
#print axioms Physmatoscopeia.defect_maximum_iff_midpoint
#print axioms Physmatoscopeia.defect_antitone_anchor
