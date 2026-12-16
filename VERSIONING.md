# SGM version and release register

## Canonical public review label

**The Super God Minima (SGM V2.0) — 2.0.0-rc.1, release candidate.** Do not describe it as final, certified or peer-reviewed.

| Artifact / identifier | Version | Meaning |
|---|---|---|
| SGM research programme | V2.0 | Research edition, not a dependency version |
| [GitHub historical review tag](https://github.com/dsc004/SGM-V2.0-Mathlib-Review/tree/v2.0.0-rc.1) | v2.0.0-rc.1 | Public review snapshot predating the full manuscript/workbook transfer |
| Existing Zenodo software record | 2.0.0rc1 (intended metadata) | Alternate spelling of release candidate 1; author-reported deposit DOI 10.5281/zenodo.25244941. Actual metadata not independently retrieved. |
| Private integration archive, audit 15 Dec 2026 | 1.0.0rc1 | Distinct earlier integration build; not the public SGM V2.0 review archive |
| [Lake formal package](formal/lakefile.toml) | 1.0.0-rc1 | Historical component package version retained from the archived formal sources; not the public release version |
| [SGM_Seven.py](SGM_Seven.py) | supplement 1.0 | Version of the GitHub single-file wrapper, not the overall SGM edition |
| [Lean toolchain](formal/lean-toolchain) | 4.19.0 | Compiler dependency |
| Mathlib | c44e0c8ee63ca166450922a373c7409c5d26b00b | Pinned dependency revision; audit used Mathlib v4.19.0 |

The private integration audit is not a certification of the public release. The historical four formal files and Python wrapper are preserved to avoid invalidating archive identity, checksums and test provenance. Main-branch research documentation and supplements are later additions, not retroactive changes to the historical tag or the deposited ZIP.

## Outstanding release metadata reconciliation

An earlier observation recorded the GitHub release as Latest despite the release-candidate tag. The tag is accessible through the repository connector; the current release object's prerelease flag could not be retrieved or edited with the available connector. If the existing release is still marked stable, edit that same release and enable **This is a pre-release**. Keep the existing tag and its assets unchanged; do not create a new release or trigger another Zenodo archive. See [existing release](https://github.com/dsc004/SGM-V2.0-Mathlib-Review/releases/tag/v2.0.0-rc.1).

The author reports publication on 16 Dec 2026. Public DOI resolution was not independently verified. Check the existing Zenodo record's version, resource type, checksum and rights in the authenticated interface; do not reserve a duplicate DOI. See [handoff](deposit/ZENODO_HANDOFF.md).

Future substantive software changes require a separately identified version and validation; documentation-only corrections do not imply a new software release.

## Evidence

Original private integration audit: SGM_Release_Audit.pdf, 15 Dec 2026, p. 1 (private archive label and withheld final certification), p. 4 (toolchain). Current repository: tagged README, formal/lakefile.toml, formal/lean-toolchain, SGM_Seven.py and deposit metadata. No compiler or regression tests were rerun for this documentation correction.
