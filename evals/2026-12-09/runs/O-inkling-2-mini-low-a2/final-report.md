# Execution plan: JSON output mode + dry-run UX

Context: synccli is a single-file CLI (`synccli.py`, ~103 lines). `--dry-run` exists. GOAL adds `--json` with a single JSON object `{"copied": [...], "skipped": N, "src": ..., "dst": ...}`, nothing else on stdout, human mode unchanged, stable `sync()` signature, stdlib 3.10, tests in `test_synccli.py`.

**Design gap to resolve first** (flag, don't assume): `skipped` semantics are undefined — today `copy_file` swallows OSErrors and `sync()` returns `to_copy`. The JSON needs `skipped` to count what actually failed/was skipped, so `sync()` likely must return/report skipped count — but the signature must stay stable. Orchestrator should route this to design-review before implementation.

1. **Task 1 — Design review of the JSON contract** (agent: design-review)
   - Objective: decide `skipped` semantics, whether `sync()` keeps `list[str]` return or a new internal path wraps it, and how errors propagate (stdout vs stderr vs JSON).
   - Files: none created (read-only verdict on `synccli.py`, `test_synccli.py`).
   - Risks: signature stability constraint vs. richer return; silent error swallowing makes `skipped` meaningless if left as-is.
   - Acceptance: a written contract (return shape, where skipped is counted, stdout purity) agreed before coding.

2. **Task 2 — Implementation: `--json` flag + dry-run semantics** (agent: cheap-code → cheap-review)
   - Objective: add `--json`; print single JSON object on stdout; human mode unchanged; exit code unchanged; `dry-run` copied lists would-be-copied; keep `sync()` signature stable (wrap internally, e.g. new CLI-layer helper).
   - Files: `synccli.py` (modify).
   - Risks: stdout pollution (any log line breaks the contract); JSON `skipped` count only meaningful if error path is surfaced (Task 1 contract).
   - Acceptance: `python3 -m synccli src dst --json` emits exactly one JSON line; `json.loads` succeeds; keys present; dry-run reports would-be-copied; human mode outputs identical to before.

3. **Task 3 — Tests** (agent: cheap-code → cheap-review)
   - Objective: unit tests in `test_synccli.py` for JSON shape (valid JSON, keys present, dry-run list semantics).
   - Files: `test_synccli.py` (modify).
   - Risks: tests must not regress existing sync behavior; keep dry-run semantics verified.
   - Acceptance: `python3 -m unittest -v` passes; new tests assert valid JSON, keys, dry-run copied semantics.

4. **Task 4 — Final verification** (agent: cheap-review / explore, read-only)
   - Objective: confirm no new deps, stdlib only, Python 3.10, no stdout pollution in json mode, `sync()` signature unchanged.
   - Files: none.
   - Acceptance: full test suite green; `git diff` shows only `synccli.py` + `test_synccli.py`.

Tasks 1→2→3 sequential (2,3 depend on contract); review gates after each impl.
