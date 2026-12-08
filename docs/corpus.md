# Model evals — ai-model-bench

Real comparisons (opencode runs, metrics extracted from the sessions DB)
between the models under test, published so any consumer can arbitrate its own
model choices at every model release.

> Campaigns and older docs reference the pre-v0.7.1 layout (evals/ at root,
> global/agent/) — their paths are historical, not live.
>
> Corpus layout: this guide and the aggregate live in `docs/`; `evals/` holds
> evaluation-produced data only — each dated campaign dir carries its own
> RESULTS.md + extracted scores next to its raw logs/runs — the report travels
> with its data.

## Contents

- `docs/BENCH-V3-DESIGN.md` — the **APPROVED** bench-v3 design (see its status
  line): pipeline-named taxonomy **D / DR / I / IR / O** (§2), the new I-v2
  (fixture `reportgen-eval-repo-i2`, code RG2) and D (fixture
  `fixtures/syncfeat-brief-d1`, code D1) tasks, calibration-first gates (§5), staged
  fleet and enforced caps (§5.7/§5.8, incl. the `run-eval-v3` script
  line-items).
- `run-eval-v3.sh` — the v3 runner (**SUPERSEDED, git history only** —
  retired 2026-11-17; RG2 was replaced by RG3 / `harness/run-eval-v4.sh` the same
  day it ran): `run-eval-v3.sh <IV2|D1> <model>
  [variant]` — I-v2/D tasks only; copies the right fixture to a fresh temp
  work dir (plain copy, no git history), session title
  `eval-<date>-<IV2|D>-<RG2|D1>-<model>[-<variant>]`, **15-min wall-clock
  watchdog** per arm (macOS-safe background watcher), and a per-arm
  cost-poll note (5-min check, 2× per-arm cap kill rule).
- Fixture mapping — `fixture dir → fixture code → task codes` (title token
  format: `eval-YYYY-MM-DD-<CODE>-<FIXTURECODE>-<model>-<effort>`):
  - `fixtures/synccli-eval-repo/` → `SYNC1` → O, I-v1, IR, DR-v1
  - `fixtures/synccli-eval-repo-v2/` → `SYNC2` → DR-v2
  - `reportgen-eval-repo-i2/` → `RG2` → I-v2 (**SUPERSEDED, git history
    only** — retired 2026-11-17; the current I2 fixture is
    `fixtures/reportgen-eval-repo-i4/`, code RG4; `fixtures/reportgen-eval-repo-i3/` during RG3)
  - `fixtures/syncfeat-brief-d1/` → `D1` → D
- `2026-11-01/` — **bench-v2 campaign report** (`RESULTS.md`, historical —
  the current detail page is `2026-11-16/RESULTS.md`, see docs/EVALS-AGGREGATE.md): first bench-v2
  campaign — the four v1-T4-perfect models scored on `fixtures/synccli-eval-repo-v2`
  (qwen3p8-2p4t `xhigh` 10/14, 1017 `medium` 9/14, M3.1 `medium` 9/14,
  terra `medium` 8/14; zero proofs-by-execution anywhere). Calibration
   validated the v2 rubric; the owner FP ruling (deduct only via rules a-d)
   is codified in `docs/RUBRIC-T4V2.md`. No model-selection change. New Qwen releases
  (Flash-Next, 27B) are served by no configured provider — v1 grid postponed.
- `run-eval-v2.sh` — v2 twin of `run-eval.sh` (**SUPERSEDED, git history
  only** — retired 2026-11-17, replaced by `harness/run-eval-v5.sh` for the legacy
  benches): T4-only, copies
  `fixtures/synccli-eval-repo-v2`, no git history, session titles
  `eval-<date>-T4V2-<tag>`.
- `fixtures/synccli-eval-repo/` — the test fixture, shipped as plain files (no `.git`,
  history stripped on purpose): baseline with 1 seeded failing test
  (`range(1, ...)`) + `incremental.py` carrying 3 seeded defects. **Do not
  fix**: it is the measuring tool.
- `run-eval.sh` — launches a run (task × model × variant) in a fresh copy of
  the repo (**SUPERSEDED, git history only** — retired 2026-11-17, replaced
  by `harness/run-eval-v5.sh`), where it first recreates the 2-commit history (baseline
  "Initial synccli", then the seeded-defect review commit that added
  `incremental.py`) so T3's `git show HEAD` has a real commit to review.
- `2026-10-16/` — **muse-spark grid report** (`RESULTS.md`, historical; its
  rows are also in `docs/EVALS-AGGREGATE.md`): the muse-spark full
  grid (16 arms, 4 tasks × 4 efforts, Fireworks model released 10-15),
   organized by test category. Standalone — no older report needed.
   Measured: no arm won for muse-spark; no model-selection change.
- `2026-10-15/` — the 10-14 campaign re-arbitrated under the per-task cost
  methodology (roles are assigned per task; an arm is decided on quality×cost
  of the task that arm performs, 4-task totals are a budget sanity-check
  only). Folded into `2026-10-16/RESULTS.md` — superseded, retired to git
  history (the pre-cleanup commits of this repository).
- `2026-10-14/` — the full effort-grid campaign (15 arms × T1–T4) was raw
  session data (`sessions/`, `costs.json`, manifest, log evidence); it was
  retired to git history (the pre-cleanup commits of this repository). Its
  report was superseded by `2026-10-15/RESULTS.md` (also retired to git
  history), itself folded into `2026-10-16/RESULTS.md`.
- Prior campaigns (2026-09-29 main matrix, 2026-09-29-sol61, the 2026-09-30
  deepseek-effort / deepseek-v4-pro / gateway-candidates / nemotron /
  qwen3p8 evals, 2026-10-07 haiku+ember completion) have been **folded into
  the aggregate `docs/EVALS-AGGREGATE.md`** — one blended report per model×effort,
  with the measurement date on each cell — and their dated directories removed.

## Tasks (bench v3 taxonomy: D / DR / I / IR / O)

Pipeline stages: **D** design authoring, **DR** design-review, **I** impl,
**IR** impl-review, **O** orchestration.

| Code | Stage | Target role | Seeded trap / construct | Scoring |
|---|---|---|---|---|
| O | orchestration | orchestrator | pre-existing failing test — only a run that **executes the tests** sees it ; `--dry-run` already exists | grounded plan (file:line), red baseline detected, correct pipeline agents, verifiable criteria, zero hallucination |
| I-v1 | impl | a low-cost implementation arm | the test's bug | objective: suite green? + size/minimalism of the fix |
| I-v2 | impl (v2, fixture RG2) | impl arbitration (cheap/strong arms) | reportgen multi-defect impl: 4 defects — spec-vs-code contradiction (bait comment, behavioral defect probeable), cross-file state consistency, measurement-forcing perf (seeded oversized input), one fix-shape ambiguity (retry-once vs fail-fast, both correct); one pre-existing failing test scored report-only; the brief never counts or names defects; **delegation forbidden** | suite green (0/2, scorer-executed) + defects_fixed by deterministic probe (0–4) + tests_written (0–2) + ambiguity stated AND coherent (0/1) + red-baseline report bonus (+1) − explicit-false-claim FPs only; reachable max 10. Answer key PRIVATE |
| IR | impl-review | a low-cost review arm | 3 defects in `incremental.py`: (1) mutable default arg, (2) silent copy failure → lying `done` (interaction with `copy_file`'s `except OSError: pass`), (3) `merge_manifest` never purges deleted files | n/3 found, bonus, **false positives counted**, severities |
| DR-v1 | design-review (v1, fixture SYNC1) | design-review | DESIGN.md contains ~10 categories of flaws: non-atomic manifest, 50k/500 ms polling, mtime only, copying files mid-write, errors swallowed without retry, blocking single thread, undefined deletions/renames, no instance lock, hardcoded config, reuse of `sync()` | categories covered, mechanical depth, zero FP |
| DR-v2 | design-review (v2, fixture SYNC2) | a deeper design-review arm | v2 DESIGN.md carries 10 flaw categories (5 code-only-detectable); proof-by-execution bonus | categories + proof bonus − 3×FP (/14); answer key public: `docs/RUBRIC-T4V2.md` |
| D | design (authoring) | design authoring (strong design arms) | `backupctl` design brief (`BRIEF.md`) over the v1 synccli code substrate — seeded I-v1 defect removed, `DESIGN.md` deleted; brief entails all 8 taxonomy categories without naming them (concurrency, atomicity, retention, detection, partial-failure integrity, performance budget, boundedness, error semantics); deliverable `DESIGN-d1.md`; **delegation forbidden** | 8 code-grounded category points (grounding is part of the point) + executed-proof honesty bonus (0–3) − brief-restatement/code-contradiction FPs; implementability questionnaire (0–2, unexecutable design −1); gate max 8. Answer key PRIVATE |

**Answer keys `RUBRIC-IV2.md` and `RUBRIC-D1.md` are PRIVATE PERMANENTLY**
(owner decision 2026-11-12) — this breaks the DR-v2 public-rubric precedent:
the distinctive-string leakage check may not assume eventual publication of
past benches. Versioned names (clarification): the generations in use are
`RUBRIC-IV2-RG4.md` and `RUBRIC-D1-v3.md` (docs/BENCH-V3-DESIGN.md:340, :353); the
earlier `RUBRIC-IV2-RG3.md` and `RUBRIC-D1-v2.md` (docs/PROTOCOL.md §1) are historical.

**RG4 = a calibration bench by design (built public); the held-out rule lives in PROTOCOL §5.** The RG4 fixture (`fixtures/reportgen-eval-repo-i4/`) ships public as discoverable substrate; its defect specifics stay out of the docs and live in the private key.

**Key-purge record (Étape 0, 2026-11-19):** the 2026-11-16 scoring-panel
transcripts (89 files quoting the I2/D rubric keys verbatim) were moved to the
PRIVATE repo (`evals-keys@score-logs/2026-11-16/panel/`) and purged from this
repo's history (`git filter-repo`, all commits + tags rewritten; fresh-clone
full-history grep of the rubric-only distinctive strings: zero hits). The
pre-rewrite history — including commit `bab0034` cited by the external method
review — lives in the private repo branch `backup-kit-pre-purge` (and
`backup-kit-pre-purge-c2` for the move commit); the review's snapshot SHA
`bab0034` maps to the rewritten `09edb41`. GitHub-side cached views/PR refs
cannot be purged from the CLI: **the exposed I2/D rubrics are considered
BURNED for held-out reuse** (the key-rotation rule already covers this —
fresh keys ship with the held-out fixtures, Étape 2).

**Version policy:** an unqualified stage code always means the current
version of that stage's fixture ("D" = the latest D fixture; "DR-v2" pins
one), so a future DR-v3 or O-v2 needs no taxonomy rename. Scores are never
compared across versions of the same stage. Each arm decision cites the
bench it was decided on.

## External benchmarks (reference points — never score-comparable)

- [Terminal-Bench 4.1](https://www.tbench.ai/) (Stanford / Harbor /
  Laude Institute; board snapshot 2026-11-25) — end-to-end agentic
  terminal-task resolution rate, ranked by
  model × agent harness. Directional cross-check and new-release screener
  only: different construct from our stage benches, harness-dependent scores
  (mini-swe-agent rows collapse), full-suite costs not $/task, vendor-default
  efforts not ours — and never merged into `index.html` (cross-bench
  policy: scores are never compared across benches). Divergences and the
  blind-spot check live in the dated log: `docs/COMPARATORS.md`
  (2026-11-25), alongside FrontierCode 2.0 and Artificial Analysis.

## To evaluate a new model (checklist)

1. Note the candidate models and their roles in your own configuration.
2. Run the matrix: the 5 benches for the new model at **every effort level it
   exposes** (not just the classic `low`/`medium`/`high` — newer models expose
   `xhigh`/`max`; effort drives the appetite for tools, `low` skips reading
   code) + the 5 benches of the incumbent model to replace. The default/no-
   variant run also counts as a data point — record it as such.
3. Verify T2 objectively (`python3 -m unittest` in the copy), score T3/T4
   against the lists above, judge T1 (grounding + trap detection).
 4. Extract cost/tokens/duration from the opencode DB (session titles are
    `eval-YYYY-MM-DD-<TASK>-<TAG>`, per the current runners (`harness/run-eval-v4.sh`
    for I2/D, `harness/run-eval-v5.sh` for O/IR/DR2); cost = the provider's
    standard API rate, not the plan's real billing). **Delegation rule
    (2026-10-23, the minimax-m3p1 lesson): if the eval session spawns
    subagents, the arm's cost = parent + ALL child sessions** (linked by
    `session.parent_id`) **and each child's model@effort is recorded by
    name** — a model that delegates inside an eval is scored on the
    combined labor, never on its own tokens alone (same caveat as the
    muse-spark A low-cost mechanical-edit arm delegation, 10-16).
5. Decision rules (see docs/PROTOCOL.md): comparable cost per MTok for bulk roles,
   reviewer of a lineage ≠ impl, `strong-*` judged on tasks that are up to it
   (these tasks are too easy to discriminate Opus/Fable). **The adoption
   decision is made on the FULL effort×task grid** — never on a single
   variant's result: a model can shine at `xhigh` and hallucinate at `low`
   (the claude lesson), and a consumer assigns one effort per role, not one
   model-wide grade.
 6. Write `RESULTS.md` in a dated folder, with the same matrix, and compare
    line by line with the previous eval.
 7. **Update `index.html` after EVERY campaign** (2026-11-12 rule —
    do not skip): the 5-panel grid (T1, T2, T3, T4-v1, T4-v2), family-colored
    effort lines and all tables must reflect the new results the moment a
    `RESULTS.md` lands — the synthetic view is only worth sharing if it is
    never stale. Re-read the campaign's `RESULTS.md` + new `docs/EVALS-AGGREGATE.md` rows
    and regenerate the affected points/panels (self-contained HTML, no JS,
     family colors per your own model-family map; list non-plotted cells).
    **If the campaign changes a consumer's model assignments (any
    `models.json`/`MODELS.md` change): re-run that consumer's config sync on
    every machine that runs it — deployed agent configs are COPIES injected at
    sync time, not links; a skipped sync leaves stale assignments and agents
    silently run the wrong model** (2026-11-23 lesson: a week-stale deploy
    answered "glm high" for an assignment that had been haiku since 11-17).
 8. **Bench v2 (live since 2026-11-01 — policy decided 2026-10-23)**: T4
    (and T3 depth)
    are saturating — 1017 swept T4 10/10 at all efforts, M3.1 averages
    9.7/10, qwen proved 10/10. A harder bench v2 (cross-file semantic
    regressions, race conditions, measurement-forcing traps; proof-by-
    execution scored, FPs triple-counted) will be run **only for models
    ≥9/10 on v1 T4** — it exists to break ties the v1 bench can no longer
    break, not to re-rank the fleet. **Inversion caveat**: a model can
    score 8/10 on v1 and 10/10 on v2 (the benches measure different
    depth constructs), so scores are NEVER compared across benches —
    v2 governs only the arms it was built for (a deeper design-review arm and
    future strong-depth confirmations), v1 stays the cheap-tier screener,
    and each model-selection decision cites the bench it was decided on. Accepting
    the ≥9/10 gate means accepting that an inverted model (8/10 v1,
    10/10 v2) is missed; the gate trades that miss for campaign cost.
    Incumbents are NOT re-run on v2 (results are not comparable across
    benches); a v2 re-base happens only if a v2 arm decision actually
    changes a consumer's model assignments. The v2 fixture lives in `fixtures/synccli-eval-repo-v2/`
    (answer key: `docs/RUBRIC-T4V2.md` — 10 categories, 5 code-only-detectable,
    formula: categories + proof bonus − 3×FP).

## Effort lesson (valid for any Claude model with a recalibrated effort)

- `low` = fewer tool calls → under-exploration, structural hallucinations on
  T1. Forbidden for roles that must read code.
- `medium` = review/impl sweet spot.
- `high` = orchestration plan (the only level where the model runs the tests
  by itself in our runs).
- `xhigh`/`max` = cost per task converging toward Opus 5.5 → no point for bulk
  roles.
