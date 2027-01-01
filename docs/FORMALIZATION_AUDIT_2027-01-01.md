# PHYSMATICS formalisation audit (2027-01-01)

## Scope and provenance

Primary source inspected: `Physmatoscopeia_Full_Cross_Route_Edition.docx`, Library file ref `turn174file2` (sections 3.3–3.11, especially pp. 62–87 / extracted lines 2846–4048). Cross-check: final journal manuscript `Manuscript(2).pdf`, Library ref `turn174file7`, especially pp. 22–23. The final manuscript explicitly describes B1–B5 and the discrete maximum as analytical checks, not additional machine certificates.

The original manuscript chain for the square-root block is:
`k^2 ≤ n < (k+1)^2`; `r=n-k^2`; `h=2k+1`; `f=√n-k`; `p=r/h`; `δ=f-p`; then `hδ=f(1-f)`.
Do not silently replace the source's definitions or domains.

## Existing Lean sources

| Source | Statements | Audit status |
|---|---|---|
| `formal/SquareRootReview.lean` | discrepancy, reflection, bounds, sharp, anchors, reverse, A1–A8 | **Formally certified in archived run only**, subject to reproducing the source commit/toolchain and exact workflow. The 25 Dec 2026 record names commit `566996699d1076d78a82398b3e29f958888843de`, run `51848624000`, job `160295959252`; it is an archived report, not proof that the present branch currently builds. |
| `formal/ReviewBridge.lean` | exact boundary, nonzero-weight rigidity, stability bound, counterexample | **Formally certified only if compiled in a successful run**; the previously inspected run skipped this file after the build setup failed. Its content is a supplemental algebraic bridge, not RH. |
| `formal/ZetaFactorIdentity.lean` | Mathlib Hurwitz-zeta special value; definitional `phiFactor` | **Formally certified statements**, but the factor definition is bookkeeping only. No independently defined Dirichlet series is identified with it. |
| `formal/CompletionLemmas.lean` | rational remainder at 124, iff characterisations, defect reverse, shell bridge, exact repetend | **Formally certified statements** if the module compiles; scope is exact rational algebra under stated hypotheses, not a physical model or open conjecture. |
| `formal/DiagnosticExtensions.lean` | centred defect, positivity, endpoint zeros, unique midpoint maximum, antitone anchor | **Formally certified statements** if the module compiles; hypotheses are real-valued and include the stated nonnegative anchor/fraction interval. |

The existing SquareRootReview file contains fourteen named theorem declarations (six base statements plus A1–A8). The archived successful verification record reports standard axioms `propext`, `Classical.choice`, `Quot.sound` and no reported `sorryAx`. This audit has not yet reproduced that run on the current branch.

## B1–B5 source audit

| Label | Exact source scope | Current classification |
|---|---|---|
| B1 | Four positive-real routes for common invariant (n^3): ((n+2)A=n^3), (B^{n+2}=n^3), (C^2=n^3), (D^{18}=n^3), with (n>0), positive route values. Includes (A=n^3/(n+2)), (B=n^{3/(n+2)}), (C=n^{3/2}), (D=n^{1/6}). | **Mathematically established in the manuscript algebra; not formally certified here.** Route B inverse is explicitly non-injective and must not be presented as uniquely invertible. |
| B2 | (R=2/(n+2)), (A/n^2=1-R), (B=CR), and (A/C^{4/3}+log B/log C=1) for (n>0,n\ne1); continuous extension of the logarithmic quotient at (n=1) is (2/3). | **Mathematically established in source; not formally certified here.** Logarithmic domain exclusion (n=1) must remain explicit. |
| B3 | For (u=e^{2\pi i m/q}), (q\in\mathbb{Z}_{>0}), (u^q=1); finite geometric sum (q^{-1}\sum_{j=0}^{q-1}u^j) equals 1 when (q\mid m), otherwise 0. Planar lattice rotation integer matrix has determinant 1 and trace (2\cos\theta); characteristic polynomial (lambda^2-2\cos\theta\lambda+1). | **Mathematically established component identities; not formally certified here.** The lattice-rotation hypotheses and crystallographic restriction need careful formal statement; source summary alone is not a complete proof of every classification consequence. |
| B4 | Bound Keplerian two-body orbit: (mu=G(M+m)), (v^2=\mu(2/r-1/a)), (ell^2=\mu a(1-e^2)), equivalently (mu=4\pi^2a^3/T^2=v^2/(2/r-1/a)=\ell^2/[a(1-e^2)]), with (a>0), (0\le e<1), (r>0). Positive-base requirement for arbitrary real exponents in IDP scaling; zero net exponent cancels (G). | **Classical orbital identities cited/rearranged; not formally certified here.** Need source attribution and exact positivity/nonzero denominator assumptions before formalisation. The IDP scaling statement is separate from Kepler's laws. |
| B5 | Reversible restatements: centred Riemann transformation at stated zero locations; ABC logarithmic inequality with (R,c,K_\epsilon>0); Beal contrapositive preserving integer/exponent restrictions; accelerated Collatz map removes only powers of two; other Millennium expressions are target conditions, not consequences of anchor identity. | **Mixed: conditional algebraic equivalences established; underlying conjectures remain conjectural/unsupported as solved.** No theorem proving RH, ABC, Beal, Collatz or other Millennium problems is asserted. Exact source-specific domains must be carried into individual statements. |

## Discrete maximum

Source pp. 62–63 / lines 2969 onward: for integer block (k^2\le n<(k+1)^2), (r=n-k^2\in\{0,\ldots,2k\}), and
[
\delta_k(r)=\sqrt{k^2+r}-k-\frac{r}{2k+1}.
]
The continuous derivative is (1/(2\sqrt{k^2+r})-1/(2k+1)), zero at (r=k+1/4), with strictly negative second derivative (-1/[4(k^2+r)^{3/2}]). Thus the continuous function rises then falls; among integer remainders the maximum is attained at one of (r=k,k+1) (for (k\ge1)). The source compares those candidates by rationalising
[
\delta_k(k+1)-\delta_k(k)=\sqrt{k^2+k+1}-\sqrt{k^2+k}-\frac1{2k+1}.
]
The strict comparison uses ((\sqrt{U+1}+\sqrt U)^2>4U+1=(2k+1)^2), (U=k^2+k>0), so the difference is negative. Hence (r=k) is the integer maximum for (k\ge1). **Analytically established in the source, not yet Lean-certified.** The block endpoints and (k=0) need separate handling if a theorem is stated for all natural (k).

## Build/CI repair record

The 1 Jan run `53070294056`, job `164335950688`, failed because Lake's default target `SGMFormal` had no root module `SGMFormal.lean`. Cache setup succeeded; all compilation steps after Lake build were skipped. Added root module commit `37e2af8edafe7b4eca3856a2bf16a4cc7c4b060c`, pinned `.lean-toolchain` commit `eb81a7f1cd57a0a5195ee1f50232bc6dd4fe34cc`, then corrected Lean module path capitalization (`Formal.*`) in commit `4dd52245d57e40f882b677f8a11824abc51f865d`.

No successful CI run has yet been observed for these repair commits. The previous workflow's `lake build` will now exercise the root imports; the per-file compile steps in `.github/workflows/lean.yml` remain in place. Do not call the current branch certified until a fresh successful run and axiom output are available.

## Outstanding source evidence

The accessible source provides B1–B5 summary statements and B1/B2 derivations in detail, but does not yet provide a complete line-by-line derivation chain for every B3–B5 claim. This audit deliberately marks those parts as conditional or incomplete rather than reconstructing missing manuscript detail. No fitted constants or new claims have been introduced.
