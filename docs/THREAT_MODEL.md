<!--
SPDX-License-Identifier: AGPL-3.0-or-later
Commercial license available
© Concepts 1996–2026 Miroslav Šotek. All rights reserved.
© Code 2020–2026 Miroslav Šotek. All rights reserved.
ORCID: 0009-0009-3560-0851
Contact: www.anulum.li | protoscience@anulum.li
SCPN Muon Fusion Core — Threat model
-->

# Threat model

Scoped to the current `architecture_only` state: the executable surface is
the validation tooling under `tools/`; the valuable content is the contract
metadata. The model is revisited whenever a new surface (adapter
implementation, solver seam, federation) is added. One asset is specific
to this family and is listed first.

## Assets

| Asset | Why it matters |
| --- | --- |
| The family's non-claim of no energy gain | the muon-catalysed field is bounded by the muon's production cost against its catalysed yield; every surface must keep that arithmetic visible, and no descriptor may be read as promising a path around it |
| `reactor-domain.json` | source of project identity; downstream projects bind to it, including the pin of the prepared registry release `1.1.0` |
| `studio/portfolio-descriptor.json` | what the portfolio layer would ingest; must never overstate maturity |
| `capability-inventory.json` | public truthfulness of "zero implemented capabilities" |
| `docs/CONTROL_ADAPTER_SPECIFICATION.md` | safety-relevant contract text (no-direct-actuation semantics; tritium, cryogenic and radiation envelope) |
| Workflow definitions | execution on hosted runners on every push and pull request |
| Licensing/provenance metadata | legal integrity of the repository |

## Trust boundaries and actors

- **Repository editor** (owner, reviewed contributor): trusted after review;
  every change passes the gate sequence.
- **Downstream consumer** (SPO, CONTROL, STUDIO tooling): trusts the
  manifest only as far as its digest and validator verdicts; must not be
  able to read more authority out of the metadata than the manifest grants.
- **Hosted CI** (GitHub Actions on the public repository, on every push
  and pull request): untrusted-by-default execution environment;
  workflows therefore carry empty top-level
  permissions, per-job least privilege, pinned action commit objects, and
  bounded timeouts.
- **Supply chain**: third-party code enters through the hash-locked Python
  sets (`requirements-*.txt`, installed with `--require-hashes`), the
  integrity-locked accessibility checker (`.github/web-checks/`), the link
  checker and the development container, both pinned by digest, the pinned
  hook revisions and the pinned GitHub Actions.

## Misuse paths and mitigations

| Misuse path | Mitigation |
| --- | --- |
| Presenting the family as an energy-gain path | the manifest's non-claims carry the explicit statement with the published numbers; README, ADR 0001 and every future model docstring repeat it; the validator enforces empty claims at `architecture_only` and evidence pointers afterwards |
| Editing the descriptor or inventory to imply implemented capability | both files are generated; `--check` drift gates in pre-commit, preflight, and CI fail on any manual edit |
| Adding a capability or claim without evidence | validator fails on non-empty `capabilities`/`claims` at `architecture_only` |
| Re-pinning the SPO registry silently, or pinning a release the map does not carry | validator fails on version/digest mismatch against the family map's source registry or, for a pending release, against the map's pending block; the pending block's digest is the one computed from the prepared patch |
| Treating review-only semantics or a Studio request as an actuator command | `spo_semantic_profile.actionable` is `false`; adapter specification defines no actuation verb; machine-protection statement is a required manifest field the validator enforces |
| Workflow tampering towards write authority | scaffold contains no write-authority workflow; permissions are empty at top level; action references must be 40-hex commit objects (the workflow guard enforces this) |
| Dependency substitution | exact version pins with sha256 digests for every locked distribution; dependabot updates land only through the full gate sequence |
| Secret introduction | no secrets exist or are needed; security-audit workflow and review gates scan the diff |

## Fail-closed behaviour

Every validator in `tools/` exits non-zero on the first unrecoverable
finding, treats a missing file, unparseable JSON, duplicate JSON keys, or an
unknown schema as failure (never as "skip"), and prints the exact failing
check. The preflight orchestrator aggregates gate results and fails if any
gate fails or cannot run — a missing tool is a failed gate, not a pass.

## Residual risks

- The ecosystem cross-check against the portfolio map runs only where the
  canonical map file is present (the local canonical checkout); a standalone
  checkout validates manifest-internal truth only. Accepted: the map is not
  distributed with the repository by design.
- Until the orchestrator lands registry `1.1.0`, the pin is to a prepared
  release; if the landed digest differs, the manifest is re-pinned in one
  governed commit and the interval is visible in the family map.
- Licence-text files and generated JSON carry no in-file provenance header
  (format constraints); REUSE.toml annotations close this gap.
- No cryptographic signing of the manifest exists yet; digest pinning covers
  integrity of derivation, not authorship. Signing is a future portfolio
  decision.
