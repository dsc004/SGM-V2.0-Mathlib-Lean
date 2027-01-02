**[TESSERACT DEV MODEL GEN-4D PROJECT](RESEARCH.md)**  
*The Laws of Reality*

**[PHYSMATICS](physmatics/README.md)** · [Cosmostellar](cosmostellar/README.md) · [Molecular Biophysmatics & Nanotechnology](molecular-biophysmatics/README.md) · [Super Bioware Nanotechnology](super-bioware/README.md)

# The 7 Questions of the Galaxy

**The Super God Minima — The Guardian of the 7 Gates**  
*The Seven Gates of Infinity*

**SGM V2.0 · DAVS-MPS · 2.0.0-rc.1**

Dr. Dhaval S. Chaudhari, M.B.B.S., M.D. (Medicine) · Independent Researcher

**Candidate proof routes · Research preprints · Independent verification**

**PREPRINT - VERIFICATION BY PEER REVIEW PENDING - FOR INDEPENDENT VERIFICATION ONLY**

The author expresses confidence in the proposed DAVS-MPS proof pathways. The mathematical record distinguishes established lemmas, reproducible diagnostics and the remaining formal verification targets.

## Route Registry · RR-01

[**SGM_Route.py**](SGM_Route.py) is an append to SGM V2.0. It provides local structural route selection using a separately supplied research catalog. It records each candidate's source, differing features and specific verification target. The catalog and private research records are not bundled with this append.

```sh
python -I SGM_Route.py self-test
python -I SGM_Route.py check-core
```

For local navigation, provide a JSON array of records with `id`, `equation_type`, `domain`, `obstruction`, `unique_step`, `verification_target` and `source` (nonempty strings). Select a route with:

```sh
python -I SGM_Route.py route --catalog local_catalog.json --equation-type "integer linear forms" --domain "analytic number theory" --obstruction "denominator-adjusted contraction"
```

An optional `--sha256` checks the exact catalog bytes against an independently retained digest. The distance rule is a newly specified routing heuristic (equation type 4, domain 2, obstruction 6), not a recovered historical metric or a theorem verifier.

**Declaration (16 December 2026):** This append preserves the SGM V2.0 mainframe, original mathematical source files, manuscript bytes, release tag and DOI. It passed 9/9 synthetic software controls; the unchanged Seven Gates supplement passed 8/8 regression tests and reproduced 7/7 archived reference diagnostics. These are software reproduction results; mathematical verification remains scoped to the individual derivations. No full private catalog is asserted to be included.

SHA-256 of the tested `SGM_Route.py`:

```
607c28925fae0e3f2a342ce41e3deb340b4a07a869b8ae419e7f525032d16ee4
```

## Universal Intake & Replay · RR-02

[**SGM_Universal.py**](SGM_Universal.py) extends the local navigation interface to an externally supplied classification atlas and optional local research catalog. It scans the supplied classification records, records coverage and supports deterministic calculation replay. The full atlas and private equation repository remain separately controlled.

The current search stage is lexical retrieval with optional RR-01 structural ranking. Cross-discipline graph-distance ranking is a separate development target. The exact verifier covers bounded univariate rational polynomial identities; other questions receive navigation and a problem-specific verification target.

```sh
python -I SGM_Universal.py self-test
python -I SGM_Universal.py route --atlas local_atlas.csv --problem "(x+1)**2=x**2+2*x+1" --context "polynomial identity" --out local_report.json
python -I SGM_Universal.py replay --atlas local_atlas.csv --report local_report.json
```

Supply the same local catalog to both commands when using structural routing. Retain input provenance and use an independently retained expected SHA-256 to check atlas bytes. Coverage counts are a completeness control, not source authentication.

## Independent calculation example · RR-03

[**Finite graph verification**](examples/verify_graph.py) provides a reproducible example outside the original research subset. The [public example input](examples/graph_input.json) yields eight spanning trees by both exact Laplacian cofactor calculation and exhaustive enumeration.

```sh
python -I examples/verify_graph.py examples/graph_input.json
```

**Verification (16 December 2026):** RR-02 passed 15/15 synthetic controls; RR-01 passed 9/9; the unchanged SGM Seven Gates supplement passed 8/8 regression tests and reproduced 7/7 reference diagnostics. RR-03 reproduced its saved canonical report exactly, with determinant 8, enumeration 8 and residual 0. Human review status: REVIEW_PENDING.

**Append declaration:** RR-02 and RR-03 extend SGM V2.0 without changing its mainframe version, historical source files, release tag or DOI. Private research data and developing mathematical derivations are separate. These verification results concern the executed software and scoped examples.

| Tested source | SHA-256 |
| --- | --- |
| `SGM_Universal.py` | `a8d1f0fc537c589ce991a01bcaa96e6e1ee7381f13cd4e9ee0f9fb17c53d9038` |
| `examples/verify_graph.py` | `72be4c1f17f1f41b7474f516f3d571c35d2583461189ba843b4d966acb2c5521` |

## Latest mathematical review

[**RH.09 — Rigidity review bridge**](RH09-REVIEW.md) · [Lean source](formal/ReviewBridge.lean)

Exact algebraic boundary, quantitative stability and counterexample. Formal verification targets: compiler validation and the global RH implication.

## Six Millennium Problems

- [Riemann Hypothesis](manuscripts/INDEX.md#riemann-hypothesis)
- [Birch and Swinnerton-Dyer Conjecture](manuscripts/INDEX.md#birch-and-swinnerton-dyer-conjecture)
- [Yang–Mills and Mass Gap](manuscripts/INDEX.md#yangmills-and-mass-gap)
- [Navier–Stokes Equations](manuscripts/INDEX.md#navierstokes-equations)
- [P vs NP](manuscripts/INDEX.md#p-vs-np)
- [Hodge Conjecture](manuscripts/INDEX.md#hodge-conjecture)

[**Poincaré Conjecture — alternative route to the established theorem**](manuscripts/INDEX.md#poincaré-conjecture)

## Explore and verify

[Physmatoscopeia](physmatics/README.md) · [DAVS-MPS](physmatics/DERIVATIONS.md#davs-mps-route--research-products-and-equation-continuity) · [RRDF](physmatics/DERIVATIONS.md#rrdf-priority-register) · [CUMS-GEN 4D](physmatics/CUMS-ROUTE.md)

[Manuscripts](manuscripts/INDEX.md) · [Python supplement](SGM_Seven.py) · [Workbooks](workbooks/INDEX.md) · [DOIs](REFERENCES.md) · [Version register](VERSIONING.md)

Independent mathematical review, counterexamples and research/evaluation licensing enquiries are welcome. See the verification register for the scope of mathematical and technical validation.

<details>
<summary>Full research background, verification instructions, provenance and rights</summary>

Dr. Dhaval S. Chaudhari, M.B.B.S., M.D. (Medicine)
I.C.U. and Critical Care Consultant

Interdisciplinary Independent Researcher in Quantum Mechanics, Thermodynamics, Relativity, Hawking Radiation, Cosmostellar Research, Molecular Biophysics, and In-Depth Investigations into Previously Unexplored Neurohormonal Interconnections.
A Multidisciplinary Approach to Innovative Medicine, Physics, Mathematics and Their Proposed Scientific Co-Applications.
PHYSMATICS | Research and Development Division | TESSERACT DEV MODEL GEN-4D PROJECT | THE LAWS OF REALITY
Surat, Gujarat, India – 395010

**PREPRINT - VERIFICATION BY PEER REVIEW PENDING - FOR INDEPENDENT VERIFICATION ONLY**

[Physmatoscopeia · Seven-question derivation register](physmatics/DERIVATIONS.md) · [RRDF priority register](physmatics/DERIVATIONS.md#rrdf-priority-register)

## Purpose of submission

SGM V2.0 is prepared for independent mathematical examination, computational reproducibility, formal verification and critical evaluation of the author's proposed solutions to all seven Millennium Problems, including an alternative mathematical approach to the established Poincaré theorem.

The primary objective is to invite mathematical scrutiny, identify potential counterexamples, examine the original derivations and evaluate the proposed DAVS-MPS framework. The PHYSMATICS Research Synthesis Engine (PRSE) supports documentation and reproducibility; it does not independently certify proofs. Constructive criticism, falsification and scientific collaboration are welcomed.

## Author's preface

[The Genesis of an Unanticipated Mathematical Journey: From Planetary Orbitals to the Seven Gates of Infinity](AUTHOR_PREFACE.md)

The first-person preface traces the evolution of PHYSMATICS from planetary orbital investigations to PHYSMATOSCOPEIA-4D, DAVS-MPS, CUMS GEN-4D and the proposed minima, Maxima and Ultima frameworks. It replaces the earlier rapid-solution chronology; it describes research motivations and hypotheses, not independently certified results.

## Citation and research provenance

Parent project DOI: [10.5281/zenodo.24648772](https://doi.org/10.5281/zenodo.24648772). Software DOI: [10.5281/zenodo.25244941](https://doi.org/10.5281/zenodo.25244941).

The author reports publishing the [SGM V2.0 software and supplements](https://zenodo.org/records/25244941) on 16 December 2026. The MD5 checksum shown at upload matched the prepared ZIP. Independent verification of public DOI resolution is pending.

[Individual Zenodo records](manuscripts/INDEX.md#individual-zenodo-records) | [Seven SGM review manuscripts (DOCX)](manuscripts/INDEX.md#sgm-review-manuscripts) | [DOI register](REFERENCES.md) | [PRSE and original handwritten/AI-assisted research declaration](PRSE.md)

[Download the four Excel workbooks and the 14,400-row CSV](workbooks/INDEX.md)

[Zenodo metadata handoff for the existing draft](deposit/ZENODO_HANDOFF.md) | [Prepared related identifiers and software metadata](deposit/zenodo-metadata.json)

## Run the seven manuscript checks

Use Python 3.10 or newer. The default check needs only [SGM_Seven.py](SGM_Seven.py) and the Python standard library. Run from the repository root.

```sh
python -I SGM_Seven.py
```

With the [SGM review manuscripts](manuscripts/INDEX.md) in place, verify their SHA-256 hashes and regenerate the PRSE dossier and JSON. Use an empty output folder. The historical dossier uses relative manuscript links and describes the original staging environment.

```sh
python -I SGM_Seven.py --manuscripts manuscripts --out results
```

The wrapper includes all eight original Python files from the SGM V2.0 PRSE review archive. It runs them in a temporary directory. The archive's historical status text is preserved. The source DOI refers to the original package. This wrapper is a GitHub supplement; presentation revision 1.0.1 updates outer messages only. Embedded source bytes, expected outputs and historical release remain unchanged.

### Verification

Python 3.12.16 passed eight tests. All seven outputs and manuscript hashes matched. The dossier and JSON matched the archived files byte for byte. A modified Hodge manuscript copy triggered a checksum failure as expected. The finite checks establish reproduction of the archived diagnostics. General claims are tracked separately in the proof-obligation register.

Optional `--lean` requires Lean 4.19.0 and the pinned Mathlib environment on LEAN_PATH. This separate compiler check was not run during packaging.

Supplement SHA-256

```
e87c1ddfc49982d07319a745171efb5a33006027f74265ab12d823e9c5633501
```

## Scope and present status

Proposed DAVS-MPS routes: Riemann Hypothesis, Birch and Swinnerton-Dyer, Yang–Mills, Navier–Stokes, P vs NP, Hodge, and an alternative investigation of the established Poincaré theorem.
The Lean files contain scoped mathematical lemmas, not complete proofs of the seven problems. Remaining unrestricted proof obligations are open.
Confidential research materials are excluded from this repository.
This public repository contains an independent Mathlib review project. The four files in `formal/` match the saved SGM V2.0 review archive byte for byte. The seven SGM review manuscripts are in [manuscripts](manuscripts/INDEX.md). The [single-file Python supplement](SGM_Seven.py) runs the checks for all seven manuscripts. The workbook companion is available under `workbooks/` and `source_data/`. No public software license has been granted. The [custom MED license](LICENSE-MED.md) retains its specific clinical grant. The [project-wide research license](LICENSE-RESEARCH.md) extends the academic evaluation model to public non-Millennium research materials; the seven Millennium Problem papers and SGM materials retain their existing terms. Defence-related research remains excluded.
The original `v2.0.0-rc.1` release predates this manuscript upload. Use the links above for the DOCX files. The tagged release is a release candidate, not a certified final release; the current GitHub release-object status requires confirmation. The main branch contains subsequent documentation and supplements. See [version reconciliation](VERSIONING.md).
Lean version 4.19.0; Mathlib revision c44e0c8ee63ca166450922a373c7409c5d26b00b.

---

[MED-based studies and clinical collaboration](CLINICAL_COLLABORATION.md) · [Cross-references to other divisions](RESEARCH.md)

[Super Bioware Nanotechnology · Institutional projects](super-bioware/README.md#institutional-projects)

[Independent CUMS-GEN 4D ROUTE](physmatics/CUMS-ROUTE.md) · [DAVS-MPS glossary and research products](physmatics/DERIVATIONS.md#davs-mps-route--research-products-and-equation-continuity)

</details>
