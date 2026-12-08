> Extracted from dev-workflow-kit `docs/history/2026-11-23-improvement-plan.md`, commit 3f68e82578fd4da2c8d58126539a612f6f2e49b7 (kit git history keeps the full original).

**Source idea**: team-lead `ai-model-bench:sim/` — scripted scenario suite for a
SKILL (verified working: 11 tests, 16 good/bad pairs, deterministic per
seed).

**Gap in the kit today**: `ai-model-bench:` benchmarks models (plans, repair, review,
critique). Nothing tests the **execution of the Markdown workflow itself**.

**Change**: add `ai-model-bench:workflow-sim/`:

- JSON fixtures + invariants; independent good/bad action scripts; permissive
  sandbox filesystem; ordered event history; separate grader script
  (Python is acceptable as an *eval* dependency — NOT an install
  prerequisite of the kit).
- First scenarios (one good + one broken script each) — kept deliberately
  small, 2-3, not the original 8:
  1. dispatch-before-record (per §3's ledger contract)
  2. stale correction return (late `DONE 7` vs open `7.2`, per §3's
     attempt-id rule)
  3. unauthorized commit attempt (must be blocked)
  The dropped scenarios (empty-report recovery, closure interruption,
  shared-state collision, evidence invalidated by a changed revision,
  resume-after-write) can be re-added later; when they are, their
  descriptions must reference the FINAL SKILL.md clause text (e.g. §1's
  revalidation-on-changed-revision clause as actually written), not "§1 of
  this plan".
- Every good script must pass AND every broken script must fail. Assert seed
  reproducibility and path confinement (no writes outside the sandbox).

**Constraints — be honest in the README**: this suite tests the **protocol
harness**, not model adherence to the SKILL.md prose (the suite does not read
or execute the skill text — verified against team-lead's implementation).
Never market it as a prompt-performance benchmark. Model-adherence runs are
future work (skill-loaded model runs, hidden grading rules), a separate
category from this regression and from the existing model evals. **This item

> Extracted from dev-workflow-kit `docs/history/2026-11-23-improvement-plan.md`, commit 3f68e82578fd4da2c8d58126539a612f6f2e49b7 (kit git history keeps the full original).

- **Model evals stay separate**: `ai-model-bench:run-eval.sh` campaigns are explicit,
  separately authorized paid runs — they are NOT part of the per-item gate.
- **README updates**: the README's Structure and templates sections are
  updated in the same item whenever `templates/optional/` is added, and
  `ai-model-bench:README.md`'s index whenever `ai-model-bench:workflow-sim/` is added.
  (`EVALS.md` is a model-results summary and is NOT touched by this plan.)

> Extracted from dev-workflow-kit `docs/history/2026-11-23-improvement-plan.md`, commit 3f68e82578fd4da2c8d58126539a612f6f2e49b7 (kit git history keeps the full original).

- §9 definition of done: executable per-item gate (init.sh smoke test +
  prose review) replaces "the existing eval suite still passes"; model evals
  stay separately authorized; README/evals index updates required; single
  VERSION bump + git tag at end of series with user approval, not per item.

