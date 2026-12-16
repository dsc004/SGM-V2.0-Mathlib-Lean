# Physmatoscopeia · Derivation register

[Dean’s Office](README.md) · [The 7 Questions of the Galaxy](../README.md) · [Manuscript editions and checksums](../manuscripts/INDEX.md)

**The Super God Minima · The Guardian of the 7 Gates**

Working register, 16 December 2026. Original manuscripts remain authoritative for their historical wording and equation numbering. This register is a navigation and audit supplement, not a certification of a proof or replacement of any DOI.

## Seven-question register

| Question | Original source and review route | Remaining proof obligation | RRDF status |
|---|---|---|---|
| 01 Riemann Hypothesis | [RH](../manuscripts/INDEX.md#riemann-hypothesis), RH.08–09; RRDF §§3–4 below | Zero correspondence, unconditional rigidity and off-line exclusion | Original RRD-01 and RRDF |
| 02 Birch and Swinnerton-Dyer | [BSD](../manuscripts/INDEX.md#birch-and-swinnerton-dyer-conjecture), v1.3, retained RRDF §§2–5 | Boundary asymptotic, rank equality and arithmetic leading coefficient | Explicit BSD-RRDF analogue, conditional |
| 03 Hodge | [Hodge](../manuscripts/INDEX.md#hodge-conjecture), Turning Faces | Global rational algebraic cycles and local-to-global correspondence | F-Grassmann connection to be audited; no asserted RRDF equivalence |
| 04 Yang–Mills | [Yang–Mills](../manuscripts/INDEX.md#yangmills-and-mass-gap) | Continuum construction, gauge covariance and uniform normalized positive gap | Transfer not yet established |
| 05 Navier–Stokes | [Navier–Stokes](../manuscripts/INDEX.md#navierstokes-equations) | Global nonlinear regularity or admissible singularity | Transfer not yet established |
| 06 P versus NP | [P vs NP](../manuscripts/INDEX.md#p-vs-np) | Worst-case polynomial time including representation cost | Transfer not yet established |
| 07 Poincaré | [Poincaré](../manuscripts/INDEX.md#poincaré-conjecture) | Audit alternative route against established theorem, including surgery, noncollapse and extinction | Transfer not yet established |

All seven original review manuscripts are downloadable from the [source index](../manuscripts/INDEX.md#sgm-review-manuscripts). The Poincaré theorem is established through Perelman’s work; the author's alternative route is a separate research claim. The other six are open in general. Full equation-by-equation transcription for all seven is not yet completed in this register.

## Required derivation record

For every original equation and derivative equation: retain source manuscript/version, original equation identifier and assumptions; state the conventional expression first, then every author transformation in order. Distinguish definitions, established results, conditional deductions, finite tests, open bridges and counterexamples. Retain both uncancelled sides with parent symbols and explicit powers, including zero versus absence, left occurrence and right emergence-lag notation where applicable. Do not silently replace equations or generalize finite tests.

- **1st GEN DAVS:** foundational definitions and original derivation ancestry.
- **2nd GEN DAVS:** bilateral pairing, centres, signs and forward/reverse checks.
- **3rd GEN DAVS:** F-Grassmann, orientation, RRDF and spatial lifts where supported.
- **CUMS-GEN 4D:** unit and dependency ancestry, domain restrictions, normalization, comparison with conventional results, and independent proof obligations.

Cross-reference the [workbooks](../workbooks/INDEX.md), [Python supplement](../SGM_Seven.py), and [DOI register](../REFERENCES.md). Preserve historical 1 ppm numerical allowance and distinguish any later 1 ppb target from achieved accuracy; neither is a proof criterion for exact mathematical claims.

## RRDF priority register

**Ramanujan–Riemann–DAVS–Grassmann.** Source: BSD Conjecture, DAVS-MPS Route, v1.3, retained appendix from RRDG_V2_Reconciled_Latest_Edit_Review_Pending.docx, §§2–5, PDF pages 14–19. Equation numbers below refer to this source. Original RRD-01 is unchanged; RRDF makes F-Grassmann explicit. BSD variants are suffixed, not replacements.

### Arithmetic to geometry

For a fixed positive integer \(n\), define the Ramanujan sum (3.1):

$$c_q(n)=\sum_{\substack{1\le a\le q\\\gcd(a,q)=1}}e^{2\pi ian/q}.$$

From the established divisor identity \(c_q(n)=\sum_{d\mid(q,n)}d\mu(q/d)\), for \(\Re s>1\), absolute convergence permits rearrangement:

$$\sum_{q\ge1}\frac{c_q(n)}{q^s}=\sum_{d\mid n}d\sum_{k\ge1}\frac{\mu(k)}{(dk)^s}=\left(\sum_{d\mid n}d^{1-s}\right)\frac1{\zeta(s)}=\frac{\sigma_{1-s}(n)}{\zeta(s)}.$$

This is RRD-01 (4.1). The displayed rearrangement is an explanatory expansion in this register. Meromorphic continuation is not convergence of the original series outside its domain.

Define \(a_q(s)=c_q(n)/q^s=u_q+iv_q\) (3.2). The DAVS counterpart pair (3.3) is \(C_q=Z+(u_q,v_q)\), \(D_q=Z-(u_q,v_q)\). Thus \(C_q+D_q=2Z\) identically and separation is \(2|a_q|\). The cancellation alone cannot identify a zero of zeta.

### F-Grassmann and RRDF

Let \(\Delta N_j=N_{j+1}-N_j\), \(L_j=\|\Delta N_j\|\). Source (2.1–2.4):

$$F_{G,j}=\Delta N_j\wedge\Delta N_{j+1},\qquad \|F_{G,j}\|=L_jL_{j+1}\sin\Theta_j.$$

In the planar representation (3.4a), write \(\Delta a_q=a_{q+1}-a_q\) and \(J_{j,k}=\Im(\overline a_j a_k)\). Expanding the product gives

$$F_{G,q}^{(2D)}=\Im[(\overline a_{q+1}-\overline a_q)(a_{q+2}-a_{q+1})]=J_{q+1,q+2}+J_{q,q+1}-J_{q,q+2}.$$

The self-product is real. The displacement face is translation invariant, unlike the positional interaction \(J_q=J_{q,q+1}\). For \(a_q=1,a_{q+1}=2,a_{q+2}=2+i\), \(J_q=0\), \(F_{G,q}^{(2D)}=1\). Source nomenclature: \(\mathrm{RRDF}=F_G[a_q(s)]\).

### M and 3F(RAH)

\(M_j=L_{j+1}/L_j\) for \(L_j>0\) (2.5). A zero denominator is undefined. Keep the positional magnitude ratio (4.4) separate from the displacement ratio (4.4a). The spatial lift in (4.5a) is \(P_q=(u_q,v_q,J_q)\); \(F_{G,q}^{(3D)}=\Delta P_q\wedge\Delta P_{q+1}\). Its Hodge-dual cross product has planar face as the third component. The lift is determined by the planar sequence; it does not add independently measured information.

### RH proof boundary

For \(s=1/2+\nu+it\), the mirror is \(s_D=1-\overline s\) (4.2), and \(s-s_D=2\nu\). Reflection symmetry alone is not confinement. For \(n=1\), RRD-01 is \(1/\zeta(s)\), whose poles correspond to zeta zeros with multiplicity. The proposed auxiliary flow does not establish zero-set preservation. Exclusion of off-line poles remains an open obligation.

### BSD-RRDF proof boundary

The source (5.3) proposes, not proves,

$$\sum_{q\ge1}\frac{c_q^{(E)}(n)}{q^s}\stackrel{?}{=}\frac{\sigma_{1-s}^{(E)}(n)}{L(E,s)}.$$

The newform-derived coefficients, numerator construction, convergence and identity require proof. Then the proposed \(a_q^{(E)}=c_q^{(E)}(n)/q^s\) and displacement face follow as defined analogues, but do not imply rank equality or the arithmetic leading coefficient. The original RRD-01 remains unchanged.

## Admission criteria for further RRDF variants

A named transfer requires a source equation, a well-defined mapping and domain, proof of the claimed invariant, counterexample testing, and a separate bridge to the actual problem statement. If any is absent, mark the transfer unestablished rather than filling the gap by analogy. Preserve original manuscripts and versioned deposits.
