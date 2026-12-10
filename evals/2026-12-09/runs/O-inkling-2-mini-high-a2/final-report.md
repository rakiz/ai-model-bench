Pre-existing state noted: `test_first_item_stale_is_included` fails on `main` (collect_stale skips index 0 — unrelated to this goal; do not silently fold into this change).

## Execution plan (ordered)

**Task 1 — Scope/semantic check (explore)** — `cheap-explore`
- Objective: confirm current CLI behavior, find all `sync()` callers, pin the one ambiguous field — `skipped` (count of unreadable/skipped files? files in dry-run? define it before coding).
- Files: read-only (`synccli.py`, `incremental.py`, `test_synccli.py`).
- Risks: unspecified `skipped` semantics → guessed JSON shape. Mitigation: explicit design decision surfaced to the human before Task 2.
- Acceptance: human-confirmed JSON schema + semantics written into the task brief; caller list of `sync()` recorded.

**Task 2 — Implementation (impl)** — `cheap-code`
- Objective: add `--json` flag to `main()`; in JSON mode print one JSON object `{"copied": [...], "skipped": N, "src": ..., "dst": ...}` to stdout and nothing else; `--dry-run --json` → `copied` lists what would be copied; keep human mode (one path per line), exit code unchanged, `sync()` signature unchanged.
- Files: `synccli.py` (modify). Likely new small helper for the JSON envelope.
- Risks: stdout contamination via logging/prints on error paths; `sync()` must stay signature-stable (dry-run result must not be re-derived).
- Acceptance: `python3 -m synccli src dst --json` emits parseable JSON with exactly the four keys on stderr-free stdout; `--dry-run` emits to_copy in `copied`; `python3 -m synccli` (no flags) output byte-identical to before.

**Task 3 — Tests (impl)** — `cheap-code`
- Objective: add unit tests to `test_synccli.py`: valid JSON parse, keys present, dry-run semantics (dry-run `copied` == would-be list, nothing written to dst), human-mode unchanged.
- Files: `test_synccli.py` (modify).
- Risks: tests asserting shape but not stdout purity; testing argparse-only behavior.
- Acceptance: new tests pass; `python3 -m unittest -v` green (excluding the pre-existing unrelated `collect_stale` failure).

**Task 4 — Review (review)** — `cheap-review` (separate session, fresh brief)
- Objective: adversarial pass of Task 2+3 diff against GOAL: stdout purity, exit code, human-mode byte-compat, signature stability, no new deps, stdlib-only, Python 3.10.
- Acceptance: reviewer returns PASS/MINOR findings; any MAJOR → back to `cheap-code`, MINOR → resume same impl session.

**Out of scope / decision point:** the failing `test_first_item_stale_is_included` (collect_stale `range(1, ...)` bug) — leave alone or fix, but only with explicit human approval; not bundled into this release.

Also note: `DESIGN.md` describes a future daemon (v2) — strictly out of scope here.
