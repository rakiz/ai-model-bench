# Changelog

All notable changes to this project are documented here.
Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
This repository had no releases before 0.1.0; later entries accumulate below this section.

## [0.10.0] - 2026-12-09

### Added

- Initial public corpus: eval methodology, harness, runners, scoring scripts and campaign data imported with machine-specific data scrubbed (`d3d44a3`).
- Design-history archive under `docs/HISTORY/` for the bench-relevant planning sections, with the full originals kept in git history (`8b8573b`).
- Bench-owned rendered leaderboard `index.html`, served from the repo root by Pages, plus the aggregate report (`84a1222`, `d51e777`).
- Tested-models registry `docs/MODELS-TESTED.md`: coverage index and catalog rates, maintained at campaign close per PROTOCOL §6 step 9 (`0d765ed`).
- Minimal workflow framework: `RULES.md`, `TODO.md`, `INPROGRESS.md`, this changelog, `LICENSE`, the `.githooks/pre-commit` gate pair and the private-inputs interface contract `docs/PRIVATE-INPUTS.md`.

### Changed

- Decoupled from the workflow kit: neutral live pages and a bench-owned leaderboard; consumer assignment vocabulary is barred from the live surface by `harness/check-decoupling.py` (`b183e54`, `f34141c`).
- Corpus reorganized into `harness/`, `docs/`, `fixtures/` and data-only `evals/`; no `.md` at `evals/` top level (`53ef4fd`, `17c5dbb`).
- Folded and superseded artifacts retired to git history; the corpus method is documented in `docs/corpus.md` (`43ad102`).
