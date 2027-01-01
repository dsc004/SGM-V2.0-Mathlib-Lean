import Lean

/-!
# PHYSMATICS diagnostic taxonomy

This module intentionally imports Lean core only. It does not import Mathlib,
modify Mathlib, or claim that any research conjecture is solved. It provides
typed labels for research diagnostics and evidence classification.
-/

namespace Physmatoscopeia.Diagnostics

inductive LemmaLevel where
  | L07
  | L08
  | L09
  deriving DecidableEq, Repr

def LemmaLevel.number : LemmaLevel → Nat
  | .L07 => 7
  | .L08 => 8
  | .L09 => 9

inductive EvidenceStatus where
  | establishedClassical
  | sourceDerivedIdentity
  | conditionalLemma
  | finiteVerified
  | leanVerified
  | unresolvedConjecture
  | sourceIncomplete
  | refuted
  deriving DecidableEq, Repr

inductive DiagnosticCode where
  | definitionOrNotationMismatch
  | domainOrQuantifierMismatch
  | dimensionalOrTypeInconsistency
  | unsupportedInference
  | circularDependency
  | missingConvergenceOrLimitJustification
  | missingUniformBound
  | positivityOrNondegeneracyGap
  | modelToTargetTransferGap
  | finiteTestMisrepresentedAsGeneralProof
  | numericalOrDiscretizationArtifact
  | provenanceOrReproducibilityGap
  deriving DecidableEq, Repr

def DiagnosticCode.identifier : DiagnosticCode → String
  | .definitionOrNotationMismatch => "PHY-D01"
  | .domainOrQuantifierMismatch => "PHY-D02"
  | .dimensionalOrTypeInconsistency => "PHY-D03"
  | .unsupportedInference => "PHY-D04"
  | .circularDependency => "PHY-D05"
  | .missingConvergenceOrLimitJustification => "PHY-D06"
  | .missingUniformBound => "PHY-D07"
  | .positivityOrNondegeneracyGap => "PHY-D08"
  | .modelToTargetTransferGap => "PHY-D09"
  | .finiteTestMisrepresentedAsGeneralProof => "PHY-D10"
  | .numericalOrDiscretizationArtifact => "PHY-D11"
  | .provenanceOrReproducibilityGap => "PHY-D12"

def allDiagnosticCodes : List DiagnosticCode :=
  [ .definitionOrNotationMismatch, .domainOrQuantifierMismatch
  , .dimensionalOrTypeInconsistency, .unsupportedInference
  , .circularDependency, .missingConvergenceOrLimitJustification
  , .missingUniformBound, .positivityOrNondegeneracyGap
  , .modelToTargetTransferGap, .finiteTestMisrepresentedAsGeneralProof
  , .numericalOrDiscretizationArtifact, .provenanceOrReproducibilityGap ]

theorem diagnostic_code_count : allDiagnosticCodes.length = 12 := by rfl

theorem diagnostic_identifiers_unique :
    (allDiagnosticCodes.map DiagnosticCode.identifier).eraseDups.length = 12 := by
  decide

theorem finite_and_lean_status_distinct :
    EvidenceStatus.finiteVerified ≠ EvidenceStatus.leanVerified := by decide

theorem conjecture_and_lean_status_distinct :
    EvidenceStatus.unresolvedConjecture ≠ EvidenceStatus.leanVerified := by decide

end Physmatoscopeia.Diagnostics

#print axioms Physmatoscopeia.Diagnostics.diagnostic_code_count
#print axioms Physmatoscopeia.Diagnostics.diagnostic_identifiers_unique
#print axioms Physmatoscopeia.Diagnostics.finite_and_lean_status_distinct
#print axioms Physmatoscopeia.Diagnostics.conjecture_and_lean_status_distinct
