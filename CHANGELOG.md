<!--
SPDX-License-Identifier: AGPL-3.0-or-later
Commercial license available
© Concepts 1996–2026 Miroslav Šotek. All rights reserved.
© Code 2020–2026 Miroslav Šotek. All rights reserved.
ORCID: 0009-0009-3560-0851
Contact: www.anulum.li | protoscience@anulum.li
SCPN Muon Fusion Core — CHANGELOG
-->

# Changelog

Each release adds its notes below this paragraph. The older entries were written
by hand.

<!-- towncrier release notes start -->

## [Unreleased]

### Changed

- A fenced block in `docs/ARCHITECTURE.md` names its language (`text`).
- Markdown and TOML files follow the new linters: table separator rows carry
  spaces; e-mail addresses are autolinked; the NOTICE title is a heading; TOML
  comments are aligned (`pyproject.toml`; the data are unchanged).
- The brand marks are those of the owner's 2026-12-08 brand kit: their
  metadata is the shared house set (title, author, description, copyright
  and licence, and the kit's name) instead of the editing tool's entries;
  the image data is unchanged, and every digest pin follows the new bytes.
- The XMP sidecar of the README artwork (`docs/assets/repo_header.xmp`)
  drops one subject entry and the source digests of the private master
  illustration and emblem; it keeps the title, the description, the
  remaining subjects, the image digest, the type and the format.
- The metadata of `docs/assets/repo_header.png` is the house set (title,
  author, description, copyright and licence, and a comment naming the
  collection and the repository) instead of the tool and provenance text it
  carried; the pixel data and every other chunk are unchanged.

### Added

- Supply-chain and CI hardening: every workflow job starts with the pinned
  egress-hardening step; the security audit scans every requirements lock
  with osv-scanner and runs the repository's own Semgrep rules
  (`.semgrep.yml`) in a digest-pinned container without network; pull
  requests get a dependency review. `tests/test_ci_hardening.py` keeps the
  arrangement in place.
- Lint hooks for YAML (yamllint), Markdown (markdownlint-cli2) and TOML
  (taplo), and a conventional-commit form check at commit-msg beside the
  trailer check.
- `SECURITY-INSIGHTS.yml`, an OpenSSF Security Insights 2.2.0 document of the
  reporting route, the owner, the licence, the linked policies, the security
  tools the workflows run and the release distribution points, and
  `MAINTAINERS.md` with the bus factor (one).
  `tests/test_security_insights.py` binds every fact the document states to
  the repository, and the surface table enrols the new file.
- The Zenodo archive of release 0.1.0 in the README and the citation file:
  a DOI badge for the concept DOI `10.5281/zenodo.24958172`, a citation paragraph naming
  the concept and version DOIs, and both DOIs in `CITATION.cff` (`doi` holds
  the concept DOI, as in the group's other cores).
- The OpenSSF Scorecard badge, now that the Scorecard workflow publishes its
  result.

## [0.1.0] - 2026-12-08

### Changed

- The README opens with the owner's illustrated header image, described by
  `docs/assets/repo_header.xmp`, carries the Buy Me a Coffee badge beside
  GitHub Sponsors and closes with the PROTOSCIENCE, ANULUM and Fortis Studio
  logos. The owner's brand marks are in `docs/assets/brand/` under
  `LicenseRef-Owner-Supplied-Emblem`; every mark and the header image are
  pinned by SHA-256 in `tests/test_brand_marks.py`, and the three files over
  the added-file limit are its only exemptions.
- The development and audit tools move to cyclonedx-bom 9.0.2, reuse 6.3.0, ruff 0.17.6, mypy 2.4.1, pytest 9.2.0, coverage 7.18.0, PyYAML 6.0.4 and types-PyYAML 6.0.12.20261206, with every lock
  regenerated; the code-scanning, Scorecard and Go set-up actions and the
  reuse and typos hooks move to their newest releases, and the Scorecard
  workflow publishes its result.
- The documentation gate reads only files git would publish, so a
  git-ignored private tree is never link-checked (it failed the gate locally
  while passing in CI, where that tree is absent). Hooks without their own
  stage list run before a commit and before a push only; commit-msg runs the
  trailer guard alone.

- Local and hosted gates check the same cohorts: `conftest.py` joins the
  typed cohort in CI, Make, pre-commit and preflight, and `make validate`
  runs the workflow audit. A parity test binds the make targets and the
  preflight plan to the hosted workflows, and an enrollment test maps every
  tracked file to exactly one gated surface.

- Install every CI dependency from hash-locked requirement sets with
  `--require-hashes`: the development toolchain, the audit and inventory
  tools. `make lock` regenerates the sets. Toolchain, action and interpreter
  pins move to their newest releases.

### Added

- `tools/check_commit_trailers.py --audit-range REV_RANGE` checks the
  messages of existing commits read-only with the commit-msg rules; exit `2`
  when the range cannot be read.
- README badge block for the evidence this repository has earned: the CI,
  CodeQL, pre-commit, security-audit and docs workflows on `main`, the
  AGPL-3.0-or-later licence, the commercial licence route and GitHub
  Sponsors, bound by a contract test; unearned services stay forbidden.
- Repository established as the architecture-only device-family
  repository for muon-catalysed fusion research (ADR 0001): the domain
  manifest pinning the prepared reactor registry release `1.1.0` with the
  namespaced extension configuration
  `scpn.reactor_systems:muon_catalysed_fusion`, a validator that admits
  namespaced identifiers and cross-checks a pending registry release
  against the family map, the derived Studio descriptor
  (`not_federated`), the generated empty capability inventory, the
  CONTROL adapter specification (`0.1.0-spec`, no implementation), the
  threat model, the uniform gate and workflow surfaces of the research
  group, and the manuscript collection skeleton. No reactor capability,
  claim, benchmark, dataset or deployable artefact exists, and no
  energy-gain statement is made.
