# SUPER GODON MINIMA — CUMS GEN-4D / IDP Formalisation Plan

Status: specification only. This file introduces no mathematical theorem and makes no claim of proof.

## Naming

The formalisation programme is titled **SUPER GODON MINIMA**. The existing GitHub repository slug remains unchanged until it can be renamed through an authorised repository-management operation.

## Layman architecture: body, wings, legs

- **BODY:** the original equation, with its source identifier, assumptions, domain and exact statement preserved.
- **IDP LEGS:** parent identities, foundational quantities, full SI-unit ancestry, and dependency/provenance tracing. Cancellations do not erase occurrences or parentage.
- **CUMS GEN-4D WINGS:** bilateral expansion, variable evolution, multidimensional relationships and propagation across forward, reverse and intermediate states.
- **DAVS CHECK:** forward/reverse consistency, reconstruction, invertibility conditions and counterexample search.

IDP grounds. CUMS GEN-4D expands. DAVS verifies consistency. Conventional simplification is performed only after the full ancestry and transformation records have been retained.

## CUMS route: formalisation stages

1. **Source equation.** Preserve the conventional equation, source/citation identifier, assumptions and domain.
2. **Parameter alphabet.** Enumerate every quantity and independently expand both sides in the seven SI base dimensions.
3. **Bilateral ancestry.** Retain each occurrence with its parent subscript, dimensional power, and numerator/denominator location. Do not erase occurrences when powers cancel.
4. **Occurrence and emergence.** Keep left-occurrence and right-emergence-lag annotations separate from ordinary dimensional exponents. Distinguish proposed absence from zero net exponent; distinguish model lag from measured delay; do not infer an inverse physical relation from a negative lag.
5. **Operations.** Formalise product, power, root, derivative and integral dimension rules. Preserve intermediate operations and dependencies even when net dimensions vanish.
6. **Reverse and roundabout audit.** Attempt reconstruction through each permitted route. Record noninvertible operations, zero denominators, branch choices, missing constraints and circular paths.
7. **Numerical monitoring.** Keep SI inputs, Planck-normalised values, internal DEV assignments, calibration constants, reference clocks, uncertainty and covariance in separate registers. Identify shared-input dependence before independent comparison.
8. **Verification.** Compare predictions and references only under matched assumptions. Label exact arithmetic, numerical reproducibility, physical measurement and independent validation separately. Record failures and counterexamples.

## Lemma-equivalence workflow

For each source equation and each CUMS stage, create a linked family of Lean declarations:

- source/body definition and explicit hypotheses;
- IDP parent and dependency representation;
- CUMS forward transformation;
- reverse reconstruction theorem with all required side conditions;
- forward-after-reverse and reverse-after-forward composition results, only where well-typed and justified;
- dimensional/ancestry preservation results;
- explicit non-invertibility or counterexample results where reconstruction is not valid;
- independent IDP preservation theorem, not inferred from numerical equality or dimensional agreement.

A forward theorem does not imply its converse. A successful inverse calculation does not by itself prove IDP. Unit agreement does not prove the physical equation.

## Required proof discipline

- Preserve the original claim; do not weaken it merely to obtain compilation.
- State all domains, nonzero conditions, branch choices and regularity assumptions explicitly.
- No sorry, admit, unreviewed axioms or hidden theorem assumptions.
- Run exact symbolic/algebraic checks and independent numerical falsification where applicable.
- Audit theorem axioms with #print axioms.
- Record Lean version, pinned Mathlib revision, source commit SHA, theorem name and compiler output for every certificate.
- Failed, incomplete or assumption-dependent results must be labelled accordingly and must not be merged as unconditional proofs.

## Initial example: Planck relation

For the body equation E=hf, retain the bilateral unit ancestry:
- LHS: kg_E^1 m_E^2 s_E^-2.
- RHS: (kg_h^1 m_h^2 s_h^-1)(s_f^-1).

The reverse rearrangement f=E/h requires h ≠ 0. Equality of net unit exponents is not a proof of the physical equation and does not erase the distinct parent ancestry.

## Scope boundary

This plan is the formalisation map, not evidence that all CUMS GEN-4D stages, IDP properties or proposed physical claims have been proved. Each theorem must be independently formalised and checked.

## SGM lemma levels and certification classes

The SGM level classifies the mathematical structure and the verification obligations of a lemma. It is **not** a ranking of importance, a claim of difficulty, or a public pass/fail grade. A theorem is assigned the lowest level that accurately describes its structure, with additional route tags where necessary. A higher level must not be imposed merely because the theorem is being reviewed by SGM.

### Level definitions

- **SGM-L0 — Foundational / natural identities.** Elementary arithmetic, definitions, propositional identities and foundational algebra whose result is already exact under ordinary mathematics. Example: (1+1=2). Certification preserves the exact proposition and its stated foundation. Do not require reverse, roundabout, physical ancestry or other inapplicable machinery. Separately record whether its embedding in the SGM formal language preserves the same result.
- **SGM-L1 — Direct algebraic lemmas.** Polynomial identities, rearrangements that do not introduce substantive domain restrictions, finite algebraic equalities and inequalities. Verify the exact statement and assumptions; use conventional algebraic laws only where they are established for the relevant operations.
- **SGM-L2 — Transformation and reconstruction lemmas.** Substitutions, normalisations, products, quotients, powers, derivatives, integrals and composed transformations. Verify forward maps, applicable reverse maps, side conditions, and both composition directions where defined. Record non-invertibility rather than forcing an inverse.
- **SGM-L3 — Discrete, root and branch-sensitive lemmas.** Square-root discrete levels, admissible branches, level transitions, boundary cases, domain restrictions and possible loss of information. Verify branch selection, existence, uniqueness where claimed, transition preservation and reconstruction only where mathematically meaningful.
- **SGM-L4 — Structured-function and analytic lemmas.** Mock theta functions, special functions, series, limits, convergence, analytic continuation and identities depending on analytic hypotheses. Preserve the exact function, domain, convergence conditions and source theorem. Separate a proved identity or special value from any broader conjectural consequence.
- **SGM-L5 — Coupled, multidomain and global lemmas.** Lemma families involving several interacting structures, global reconstruction, spectral or geometric conditions, or substantial cross-domain dependencies. Require explicit dependency graphs, intermediate results, counterexample searches and independently checked composition obligations. A global conjecture is not certified merely because component lemmas compile.

### Orthogonal route tags

The following are independent tags, not automatic higher levels:

- **IDP:** parent identity, ancestry and dependency preservation.
- **CUMS:** bilateral dimensional and occurrence accounting, emergence annotations and propagation.
- **DAVS:** duality, forward/reverse consistency and reconstruction.
- **NUM:** numerical reproduction, uncertainty and calibration dependencies.
- **PHYS:** physical interpretation and empirical correspondence.

A lemma receives only the tags relevant to its proposition. For example, (1+1=2) is naturally SGM-L0 and does not acquire an IDP or PHYS obligation merely by entering the register. A square-root discrete-level result may be SGM-L3 with DAVS and IDP tags if its claim includes reconstruction and identity ancestry. A mock-theta identity may be SGM-L4, with CUMS or DAVS tags only when those routes genuinely apply.

### Two-route evidence and reconciliation

Every earlier result is assessed on two distinct tracks:

1. **Original-proof track:** preserve the exact proposition, proof route, assumptions, source, and what the original evidence actually establishes.
2. **SGM-route track:** encode the same proposition, not a silently strengthened or weakened substitute, and apply only the SGM obligations relevant to its level and route tags.

A third, private **reconciliation record** compares the two tracks. It records whether SGM preserves the original result, independently reconstructs it, exposes an unmet applicable obligation, or cannot yet represent the original proposition faithfully.

The public certificate reports only **PASS** or **FAIL**. Internally, retain the reason, evidence, applicability decisions, counterexamples, unresolved assumptions and route-specific findings. Insufficient evidence is not represented as a mathematical counterexample; it nevertheless cannot receive PASS.

### Certification outcomes and safeguards

- **Natural pass:** the original exact result is valid and the applicable SGM representation preserves that same result. No irrelevant advanced checks are imposed.
- **SGM reconstruction pass:** the original result is independently reproduced through the applicable SGM route.
- **Discrepancy / fail:** an applicable requirement is contradicted, the proposition changes, or a required proof obligation remains unestablished. State which case applies in the private record.
- **Not applicable:** a route obligation has no mathematical meaning for the proposition. This is not a failure.
- **Pending evidence:** the available record is insufficient. It must not be promoted to PASS.

The SGM algebra itself must be defined and its operational laws proved or explicitly declared as assumptions before those laws are used to certify SGM results. Do not assume that every ordinary algebraic law transfers automatically to newly defined SGM operations. Maintain separate original-proof, SGM-route and reconciliation certificates, with theorem names, assumptions, Lean and Mathlib versions, source commit, compiler output and axiom audit.

This level system is a proposed classification and workflow. It does not certify any additional theorem by its inclusion here.
