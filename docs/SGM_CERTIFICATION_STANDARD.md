# PHYSMATICS SGM certification standard (Mathlib-independent)

Version 1.0.0 | 2027-01-01

## Purpose and boundary
This independent certification system does not import, patch, vendor, or require Mathlib. Lean core may be used for small trusted definitions where available, but certification is not dependent on a Mathlib build. If a Mathlib checkout, package, or build is missing, inconsistent, or corrupted, record the incident and continue with source audit, exact algebra, independent computation, and the diagnostic registry. Never attempt to repair Mathlib as part of SGM certification.

A certificate states exactly what was checked, against which source revision, under which assumptions, and by which independent methods. It is not journal acceptance, external endorsement, or proof of an unresolved conjecture.

## SGM-L structural levels
| Level | Name | Required review |
|---|---|---|
| SGM-L0 | Foundational identities | Definitions, domains, conventions, units/types, invariants and exact source correspondence. |
| SGM-L1 | Direct algebra | Exact symbolic transformations, substitutions, factorisations, inequalities and equivalences; side conditions explicit. |
| SGM-L2 | Transformations and reconstruction | Invertibility, maps, reconstruction, coordinate changes, normalization and uniqueness/non-uniqueness. |
| SGM-L3 | Discrete and branch-sensitive | Integer/lattice effects, parity, branch choices, endpoints, finite cases, modular arithmetic and exceptions. |
| SGM-L4 | Structured analysis | Limits, convergence, continuity, differentiability, integral transforms, spectral/functional constructions and uniform estimates. |
| SGM-L5 | Coupled/global closure | Coupled systems, global transfer, compactness/coercivity, universal quantifiers and full target theorem closure. |

These are structural obligation levels, not quality grades. A result may require several levels; assign the highest indispensable level and retain lower-level dependencies. A level assignment is not a proof.

## Independent certificate classes
- C0 Source integrity: exact manuscript/source revision, definitions, provenance, hashes and reproducibility.
- C1 Statement fidelity: exact theorem statement, quantifiers, domains, hypotheses, conventions and equivalence to source.
- C2 Derivation: line-by-line algebra/analysis and dependency graph.
- C3 Computation: reproducible code, exact arithmetic or outward-rounded interval evidence, error budget and tests.
- C4 Formal verification: exact theorem source, compiler/toolchain, imports, build command, axiom report and commit. Lean core and Mathlib-backed records are distinguished. Selected scalar identities never certify the surrounding analytic theorem.
- C5 Falsification and external-input audit: counterexamples, boundary cases, alternative derivations, cited theorem matching, premise independence and circularity audit.

Each class uses NOT_STARTED, IN_REVIEW, PASS, CONDITIONAL, FAIL, BLOCKED or NOT_APPLICABLE. Overall status cannot be PASS if any mandatory class is conditional, failed or blocked.

## Claim boundary
Finite computation is not universal proof. Conditional results remain conditional until every premise is discharged. External theorems must be attributed and statement-matched. Numerical agreement does not establish analytic continuation, rank equality, finiteness of Sha, or a general leading-coefficient formula. L0-L3 certification does not imply L4-L5 closure. Unresolved conjectures remain unresolved.

## Alternative repository protection
The connected GitHub interface does not expose ruleset-write or branch-protection-write actions. Therefore this project uses defense-in-depth, without falsely claiming server-side protection:
1. Keep work on dedicated diagnostics branches and submit draft PRs; never commit directly to main or research branches.
2. Every certification PR carries a source commit, file-change inventory, integrity manifest, and independent CI results.
3. CI rejects changes to Mathlib/foundation paths and validates certification data and provenance.
4. Maintain an append-only certification ledger. Corrections create a new version and supersede the old record; never rewrite historical certificates.
5. Use immutable release tags only when the repository owner creates and verifies them.
6. Require human diff and CI review before merge. Passing CI is evidence, not a server-side merge lock.

This is procedural and CI-based defense-in-depth. It cannot prevent an administrator or token with write access from force-pushing or deleting a branch. Server-enforced rulesets must be enabled separately in GitHub settings if that capability becomes available.
