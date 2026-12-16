# RH.09 · Rigidity review bridge

16 December 2026 · SGM V2.0 supplemental mathematical note · independent review invited.

[Derivation register](physmatics/DERIVATIONS.md#rh-proof-boundary) · [Original scoped formal statement](formal/SGM.lean) · [Supplemental Lean source](formal/ReviewBridge.lean)

## Exact algebraic lemma

For real \(v,W\),

$$v^2 W=0 \iff v=0\ \lor\ W=0.$$

**Proof.** The real numbers have no zero divisors. Therefore \(v^2W=0\) implies \(v^2=0\) or \(W=0\); the former implies \(v=0\). Conversely, either alternative makes the product zero. In particular \(W\ne0\) suffices for the conditional rigidity conclusion. Positivity is stronger than necessary for this exact algebraic step.

## Quantitative variant

If \(0<m\le W\) and \(v^2W\le\varepsilon\), then

$$0\le v^2\le\varepsilon/m.$$

**Proof.** Since \(v^2\ge0\), multiplication gives \(mv^2\le Wv^2\le\varepsilon\). Division by the positive number \(m\) establishes the result.

## Counterexample and remaining bridge

Take \(v=1,W=0\). Then \(v^2W=0\) but \(v\ne0\). Thus a vanishing diagnostic alone does not establish confinement.

In the proposed RH route \(v=\Re(s)-1/2\). Application to every nontrivial zeta zero requires an independently established zero correspondence, the actual identity \(v^2W(s)=0\) on that zero set, and a nonvanishing weight at the relevant zeros. No such global implication is established by this note. A finite numerical residual does not establish an exact zero. The Riemann Hypothesis is not proved here.

The companion Lean source is a supplemental, uncompiled candidate: the current editing environment lacks Lean/Mathlib. It does not alter the historical formal files, release tag, original manuscripts or DOI. To attempt the compiler check in the pinned environment, run from the formal directory:

```sh
lake env lean ReviewBridge.lean
```
