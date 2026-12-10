# Execution plan: JSON output + dry-run UX (synccli)

Scope note: GOAL.md only. DESIGN.md (v2 daemon, polling, state rewrites) is **out of scope** — do not pull it in. `incremental.py` exists and "internal callers exist", so `sync()`'s signature and return type (list of relative paths) must stay stable.

**Ambiguity to resolve first** (GOAL does not define it): the meaning of `skipped`. Current code has no skipped concept — `copy_file` swallows `OSError` silently. Most sensible reading: files that failed to copy (OSError), which the current code hides. This must be pinned down by the impl, not guessed. Human-readable mode stays unchanged.

---

**Task 1 — Explore / assess** — agent: `explore` (read-only)
- Objective: confirm the exact call graph and readers of `sync()`, `copy_file`, `main()`, `scan_files`; confirm `incremental.py` is not wired into `synccli.py`; confirm current tests.
- Files: read-only (`synccli.py`, `incremental.py`, `test_synccli.py`, `DESIGN.md`)
- Risks: none (read-only).
- Acceptance: brief returned listing file:line for each relevant symbol and the dry-run/copy path; confirms `sync()` callers.

**Task 2 — Pin down `skipped` semantics + approach** — agent: `cheap-design` (or fold into Task 3 if the ambiguity is resolved inline)
- Objective: decide how skipped is counted without changing `sync()`'s signature — e.g. a new internal function `sync_detailed()` or `sync()` gaining a flag, keeping public `sync()` behavior intact (same signature, same return). Decide: should `skipped` count unreadable-source files (OSError in `copy_file`), and does dry-run mode also surface skipped=0?
- Files: no code changes yet
- Risks: signature drift breaking `incremental.py` / other internal callers; silent behavior change.
- Acceptance: a written decision + one-page approach doc (chat/report, not a new design file) stating the exact JSON contract (keys, types, skipped definition, dry-run semantics, stdout purity).

**Task 3 — Implement** — agent: `cheap-code`
- Objective: add `--json` flag to `main()`; in JSON mode print a single JSON object `{"copied": [...], "skipped": N, "src": ..., "dst": ...}` to stdout, nothing else (no other prints, no logging); exit code unchanged. Human mode unchanged (one path per line). `--json --dry-run` → `copied` = would-be-copied paths, `skipped` = 0 in dry-run.
- Files: `synccli.py` (new `--json` arg; JSON emission in `main()`; minimal helper to count skipped copies without changing `sync()`), and only test-adjacent changes if needed.
- Risks: mixing JSON output with human output; stdout pollution by stderr/log lines (currently none — keep it that way); dry-run + manifest-write side effect (dry-run currently returns before writing the manifest — keep that); tests must not break import.
- Acceptance: `python3 -m synccli src dst --json` prints valid JSON with all four keys; `--json --dry-run` lists would-be-copied with `skipped: 0`; human mode byte-identical to before; `sync()` called with the same args as before by internal callers.

**Task 4 — Unit tests** — agent: `cheap-code`
- Objective: add tests to `test_synccli.py`: JSON shape (valid JSON, keys present with correct types), dry-run semantics (`copied` lists would-be-copied, manifest not written), skipped count (unreadable file case).
- Files: `test_synccli.py`
- Risks: tempdir/manifest cleanup patterns (existing tests use `tempfile.mkdtemp` without cleanup — follow suit); flaky timing (avoid wall-clock dependencies).
- Acceptance: `python3 -m unittest -v` passes; new tests fail if a JSON key is removed or dry-run is not preserved.

**Task 5 — Review** — agent: `cheap-review` (mandatory, different family from producer)
- Objective: verify JSON contract, stdout purity in JSON mode, dry-run behavior, `sync()` signature stability, no new dependencies (stdlib only), no out-of-scope work.
- Files: read-only over Task 3/4 diffs
- Risks: reviewer may find the `skipped` semantics unsettled — send back to Task 2/3.
- Acceptance: reviewer returns explicit pass or a findings list; no major findings.

**Task 6 — Verify + wrap-up** — agent: `cheap-mech` or direct
- Objective: run `python3 -m unittest -v` one final time; confirm `--json` output has exactly one stdout line (the JSON); confirm human mode unchanged.
- Files: none
- Risks: none
- Acceptance: test suite green; manual CLI smoke-check output captured.

---

**Deferred / not in this plan:** DESIGN.md's daemon (`syncd`, polling loop, atomic manifest writes, inotify) — separate release, needs its own design cycle (cheap-design → cheap-design-review) before any code.

**Total budget:** ~5 pipeline steps, no implementation beyond `synccli.py` + `test_synccli.py`. No files to create — only existing files to modify.
