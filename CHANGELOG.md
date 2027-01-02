# Changelog — Glee-fullyTools-FoundRy

All notable changes to this repository are recorded here.
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.0.0/).

---

## [Unreleased]

### Changed, January 2, 2027
- Check text files out with LF on every computer, so Windows clones no longer list unchanged files as modified. A test checks the rule. No stored file changes.

### Changed, January 1, 2027
- Eighteen preserved `AGENTS.md` files no longer link to private Notion pages. Their receipts and the migration register record the change as `sanitized-snapshot`.
- `LICENSE.md` and the README now say that parts with their own license file, such as the Glee-fully Toolbox plugin, follow that license.
- The Toolbox plugin test record includes an install straight from GitHub.
- Glee-fully Toolbox 0.1.1: Menu Conductor scales an ingredient by only the portions that contain it, so a beef-free portion no longer adds beef to the shopping list. The separate Menu Conductor workflow plugin is unchanged.

### Added, December 31, 2026
- Glee-fully Toolbox 0.1.0, one plugin with seven family skills that carry all 42 Tool-ettes as reference files. A build script generates it from the capability skills, and a test fails when the two differ.
- Marketplace files for Claude Code and Codex, a set of 54 routing cases and a test record.
- Application checks now also run when a capability skill, product record or plugin file changes.

### Changed, December 31, 2026
- The 2025 essay on custom GPTs in `docs/source-material/` told a prototype's story as a real company's launch, with results and a quotation that had no source. That example is now marked as hypothetical and names no company.
- Two skill notes and one sample prompt use general wording for employer and client material.
- The README and the workbench's universe list link AskJamie FoundRy to its public page on askjamie.bot, because its repository is private.

### Added, December 12, 2026
- DominoOS design note under Organized Life, preserved from a private capture dated 2026-06-14. It is source material, not a registered capability, so the migration register and canon are unchanged.

### Added, September 27, 2026
- Portable capability direction: legacy GPT sources to skills, then host adapters.
- Source-preserving draft derivation, portability records and evidence invalidation.
- Plugin and connector blueprint templates and non-installable export contracts.
- Product subtree destination and explicit not-yet-inventoried migration register.

### Changed
- Use stable publisher-tagged Mermaid releases in the technology audit after repeated npm registry timeouts.
- Update the source web template's Mermaid CDN pin from 12.0.0 to 12.2.0 after release review.
- Agent Skills lead the workbench; GPT authoring is labeled as legacy source capture.
- Skill export metadata handles long names/descriptions and documents extraction.
- Existing v1 records, backups and canonical source material remain preserved.

### Planned
- Populate `canon/dataledger-narrative-v3.md` with finalized narrative clauses
- Populate `canon/dataledger-ideation-v3.md` with active idea seeds
- Populate `canon/dataledger-archive-v3.md` with retired entities
- Populate `canon/dataledger-processing-v3.md` as legacy scaffold if needed
- Add child-repo registry to `canon/dataledger-registry-v3.md`

---

## [3.1.0] — 2025-09-14

### Added
- Repository established as relay FoundRy for the Glee-fully ecosystem
- `AGENTS.md` authority chain: OKHP3/OverKill-Hill → Glee-fullyTools-FoundRy → child repos
- `manifest.yaml` foundry metadata
- `README.md` scope and responsibilities
- Governance framework and Canon system

### Changed
- Deprioritized `dataledger-processing-v3.md` — legacy scaffolds only
- Hydration-first runtime control mandated; prompt-local memory disallowed

---

## [3.0.1] — 2025-09-08

### Added
- Repository established as relay FoundRy for the Glee-fully ecosystem
- `AGENTS.md` authority chain: OKHP3/OverKill-Hill → Glee-fullyTools-FoundRy → child repos
- `manifest.yaml` foundry metadata
- `README.md` scope and responsibilities
- Governance framework and Canon system

### Changed
- Deprioritized `dataledger-processing-v3.md` — legacy scaffolds only
- Hydration-first runtime control mandated; prompt-local memory disallowed

---

## [2.0.0] — 2025-07-28

### Added
- Repository established as relay FoundRy for the Glee-fully ecosystem
- `AGENTS.md` authority chain: OKHP3/OverKill-Hill → Glee-fullyTools-FoundRy → child repos
- `manifest.yaml` foundry metadata
- `README.md` scope and responsibilities
- Governance framework and Canon system

## [1.0.0] — Initial Forge

### Added
- Repository established as relay FoundRy for the Glee-fully ecosystem
- `AGENTS.md` authority chain: OKHP3/OverKill-Hill → Glee-fullyTools-FoundRy → child repos
- `manifest.yaml` foundry metadata
- `README.md` scope and responsibilities
- Governance framework and Canon system

## 2026-09-20: Reviewed maintenance corrections

- Bind cleanup plans to reviewed remote SHAs, protect checked-out branches, and isolate native telemetry runs.
- Correct local runner paths, catalog identity, committed-byte evidence hashes, and accepted task revisions.
- Repair Windows path handling, QA proxy origins and process cleanup; use Python for ZIP extraction.
- Remove duplicate inherited export tests and report unavailable Windows symlink privileges explicitly.
- Reconcile historical visibility and pilot handoff wording without changing license grants or private-state boundaries.
- Update the source template to Mermaid 12 with explicit Dagre layout and classic look after a bounded Chromium comparison.
