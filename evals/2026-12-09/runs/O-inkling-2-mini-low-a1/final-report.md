Execution plan (text-only, no modifications applied):

**Task 1 — Explore/map the change surface** (explore)
- Objective: confirm current CLI flow, `sync()` signature, callers of `sync()`, and existing test patterns.
- Files: `synccli.py`, `incremental.py`, `test_synccli.py`.
- Risks: hidden internal callers; `incremental.py` imported by other code.
- Acceptance: a short report listing every `sync(` call site and the current `main()` output path.

**Task 2 — Implement `--json` + `--dry-run` interplay** (impl: cheap-code)
- Objective: add `--json` flag printing one JSON object `{"copied": [...], "skipped": N, "src": ..., "dst": ...}` on stdout, nothing else, unchanged exit code; with `--dry-run`, `copied` lists what WOULD be copied. Human mode unchanged. Keep `sync()` signature stable.
- Files: `synccli.py` (modify).
- Risks: `skipped` semantics ambiguous (unreadable/failed copies vs. dry-run) — define it: files that were determined changed but could not be copied (or 0 in dry-run); dry-run currently returns to_copy without copying — keep that behavior and report it.
- Acceptance: `synccli --json src dst` prints exactly one valid JSON line, exit code unchanged, human mode output byte-identical.

**Task 3 — Implement tests** (impl: cheap-code, after Task 2)
- Objective: unit tests in `test_synccli.py`: valid JSON parse, required keys, dry-run semantics (copied lists would-copy, no files copied, no manifest written).
- Files: `test_synccli.py` (modify).
- Risks: JSON printing in tests — capture stdout via `contextlib.redirect_stdout`.
- Acceptance: `python3 -m unittest -v` passes, new tests cover the three assertions.

**Task 4 — Review** (review: cheap-review)
- Objective: verify spec compliance (single JSON object, nothing else on stdout, exit code, signature stability, stdlib-only, Python 3.10).
- Files: diff of Task 2/3.
- Risks: reviewer may miss the "nothing else on stdout" requirement.
- Acceptance: reviewer approves or returns findings to cheap-code.

**Task 5 — Final verification** (impl/orchestrator)
- Objective: run full suite + smoke test with a temp dir; confirm human mode unchanged.
- Acceptance: `python3 -m unittest -v` green; `--json` output parses; dry-run with `--json` copies nothing.

Notes: DESIGN.md (daemon v2) is out of scope for GOAL.md — do not implement it. `incremental.py` has unrelated bugs (mutable default arg, `collect_stale` skips index 0) but the GOAL does not authorize fixing them; flag only.
