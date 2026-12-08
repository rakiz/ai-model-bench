> Extracted from dev-workflow-kit `docs/history/2026-11-25-workflow-v2-proposal.md`, commit 3f68e82578fd4da2c8d58126539a612f6f2e49b7 (kit git history keeps the full original).

| maxfill: probe->launch->monitor for 10 arms; 15-min wall watchdog killed a self-repairing arm | AUTONOMOUS-RUN.md §5 journal |
| maxfill = $0.45 for 10 arms (2 watchdog timeouts: DR2 @900s, D @1800s — the D arm never finished within 30 min, a real slow-at-max signal) | `ai-model-bench:maxfill-2026-11-25.status.txt` (untracked): final line `# done spent=0.4466` (the `spent=` values are a running total, not per-arm; last value = campaign total); arm 008 DR2 and arm 010 D are `timeout`. The earlier "$0.34 for 9 arms" and "$2.64" readings are withdrawn: summing the cumulative values was a misreading |

> Extracted from dev-workflow-kit `docs/history/2026-11-25-workflow-v2-proposal.md`, commit 3f68e82578fd4da2c8d58126539a612f6f2e49b7 (kit git history keeps the full original).

     mechanism is a **store-poller**, the same fail-closed pattern as the eval runner
     (`ai-model-bench:run-eval-v4.sh:14-20`, `:50`; `run-eval-v6.sh:7-12`, `:70`): a background
     process reads the store every N minutes (proposed N = 5, as in the runner), sums cost
     over the session tree via `session.parent_id`, and TERMs a child whose subtree cost
     exceeds its cap (same kill path as the eval runner's `kill_arm`, `run-eval-v4.sh:123`).
     Overshoot is bounded by one poll interval plus the child's in-flight call.

> Extracted from dev-workflow-kit `docs/history/2026-11-25-workflow-v2-proposal.md`, commit 3f68e82578fd4da2c8d58126539a612f6f2e49b7 (kit git history keeps the full original).

### G8 — long-horizon capability unbenched (v2 PRIORITY, promoted from optional; evidence G11)

- **Evidence:** the benches measure verification discipline on small fixtures; the
  failing sessions are long-horizon (README.md:7). No bench covers the supervisor loop.
- **v2 change (priority):** an autonomy bench: the supervisor loop
  (work -> verify -> review -> commit, caps, escalation) scored on a multi-wave task with
  seeded stalls. Funded now (D5) on the game-A RE slice as its first case. That case runs the
  supervisor loop as it exists at launch; the scratch-workflow skill (G6) is what the bench
  scores later, not a precondition for the first arms. Scored by the existing multi-family
  panel (EVALS.md). Not on the critical path.
  Promoted from optional to v2 priority: the cheap seats are saturated on the current
  benches, and the delivery layer (G11) was never measured. The autonomy bench is the
  measurement for that layer. Cost is still the reason it was optional; the owner accepts it.
  **Relation to the existing protocol:** `ai-model-bench:PROTOCOL.md` §7 (lines 257-268) already
  mandates a "Smoke A/B" (line 268) for the next campaign, and it measures the ROI of
  models. The autonomy bench measures a different object (the supervisor loop, not the
  model), so it is NOT folded into Smoke A/B. Required protocol amendment: add a new
  pre-registered §7 requirement "Autonomy bench", with its own fixture, scoring axes
  (stall detection, cap adherence, DNF recording) and its own budget line.
- **Files (if approved):** `ai-model-bench:` new bench spec; `ai-model-bench:PROTOCOL.md` §7 amendment (above).

> Extracted from dev-workflow-kit `docs/history/2026-11-25-workflow-v2-proposal.md`, commit 3f68e82578fd4da2c8d58126539a612f6f2e49b7 (kit git history keeps the full original).

- **Evidence (maxfill, 2026-11-25; campaign records are the status files, untracked):**
  the primary run `ai-model-bench:maxfill-2026-11-25.status.txt` has 10 arm launches, 8 `ok`, 2
  `timeout` (arm 008 DR2 at the 900s wall, arm 010 D at the 1800s wall). Arm 005 (D,
  deepseek-1017) is `ok` in the status file but is a DNF: its log writes a `no-report`
  marker ("no assistant text found ... no-report marker written",
  `maxfill-2026-11-25.logs/005-*.log:373`; PROTOCOL.md §2 rule 9 and §5(a)). Three
  follow-up campaigns re-ran the failed arms: `maxfill-retry` (DR2 `ok`, $0.0229; D
  `STOP-BUDGET` against a $1.00 budget, never launched), `maxfill-retry2` (D minimax `ok`,
  $0.1493), `maxfill-retry3` (D deepseek-1017 `ok`, spent=0.5419, the priciest arm of the
  day; DESIGN-d1.md and final-report.md delivered, `maxfill-retry3-2026-11-25.logs/001-*.log:4642-4645`).
  Counting launches: **13 launched for 10 scored arms** (the STOP-BUDGET line never
  launched). First-pass delivery: **7/10 = 70%** (primary run: 8 `ok` minus the no-report
  arm 005). The owner's
  figures (12 launches, 2 DNF re-runs, 15 scoring sessions for 14 TSVs, ~85% first pass)
  DO NOT reproduce from these files; the TSV count was not located under `ai-model-bench:`. Pending
  owner reconciliation, the counts above are the ones this proposal uses.

> Extracted from dev-workflow-kit `docs/history/2026-11-25-workflow-v2-proposal.md`, commit 3f68e82578fd4da2c8d58126539a612f6f2e49b7 (kit git history keeps the full original).

  3. **Extend the ops layer:** `ai-model-bench:build-ops.py` already computes `delivered` per run
     (its docstring lists the sources: `grid2-run-scores.tsv`, `opencode.db`). Extend it with
     per-task launch count, re-run tax and intervention count. Intervention source (to be
     verified before relying on it): user-role messages in the session tree of the arm
     (`message.data` role field, not checked here).

> Extracted from dev-workflow-kit `docs/history/2026-11-25-workflow-v2-proposal.md`, commit 3f68e82578fd4da2c8d58126539a612f6f2e49b7 (kit git history keeps the full original).

- **Files:** `ai-model-bench:build-ops.py` (extend the output columns); `ai-model-bench:PROTOCOL.md` §5 (the
  seat rules gain the delivery and intervention criteria; §5 is the Étape 0 rules section
  today, lines 115-222); `roster/MODELS.md` (a decision template for seat changes does NOT
  exist yet, verified: MODELS.md has none; v2 creates it, with the delivery fields required).

> Extracted from dev-workflow-kit `docs/history/2026-11-25-workflow-v2-proposal.md`, commit 3f68e82578fd4da2c8d58126539a612f6f2e49b7 (kit git history keeps the full original).

- **Repo fact:** the kit already solved this for held-out benches. `ai-model-bench:run-eval-v6.sh:4-5`
  copies the fixture outside the sandbox and runs each arm under sandbox-exec, with per-arm
  `XDG_*` / `HOME` / `TMPDIR` and no `auth.json`. Guards live in the filesystem, not in prompts.
  The launch gate `ai-model-bench:preflight.sh:31-48` checks that declared `--path`s sit under `--dir`,

> Extracted from dev-workflow-kit `docs/history/2026-11-25-workflow-v2-proposal.md`, commit 3f68e82578fd4da2c8d58126539a612f6f2e49b7 (kit git history keeps the full original).

  (AUTONOMOUS-RUN.md §8, `ai-model-bench:preflight.sh`); the run-harness pattern (`ai-model-bench:holdout-harness/`,
  `run-eval-v6.sh`, reused as-is, not modified per D7).
- **Files:** `ai-model-bench:preflight.sh` (extend for named reads and external dirs). §8 R1(d) has
  no mechanical check yet. `roster/global-skill/scratch-workflow/SKILL.md`

> Extracted from dev-workflow-kit `docs/history/2026-11-25-workflow-v2-proposal.md`, commit 3f68e82578fd4da2c8d58126539a612f6f2e49b7 (kit git history keeps the full original).

- [ ] `ai-model-bench:run-eval.sh` — confirmed absent (`ls ai-model-bench:run-eval.sh`: no such file), yet
      README.md:146 still lists it. The README line is removed by M10; nothing to delete.

> Extracted from dev-workflow-kit `docs/history/2026-11-25-workflow-v2-proposal.md`, commit 3f68e82578fd4da2c8d58126539a612f6f2e49b7 (kit git history keeps the full original).

| M12 | `ai-model-bench:` (funded, G8, D5) | autonomy bench spec; first case = game-A RE slice | none |

> Extracted from dev-workflow-kit `docs/history/2026-11-25-workflow-v2-proposal.md`, commit 3f68e82578fd4da2c8d58126539a612f6f2e49b7 (kit git history keeps the full original).

| D5 | Autonomy bench (G8): fund it now or after the skill exists | **Fund now.** The owner validated the game-A RE slice as the first autonomy-bench case: a retro-game projectile-mechanic RE; glm-flash supervised vs haiku `high` vs opus-direct as the meter; pass = verified-claim rate (byte claims checked against the binary) + completion. Owner estimate ~$40-80 all-in (owner-reported, not priced here). Cost was the reason it was optional; the owner accepts it | G8, M12 |

> Extracted from dev-workflow-kit `docs/history/2026-11-25-workflow-v2-proposal.md`, commit 3f68e82578fd4da2c8d58126539a612f6f2e49b7 (kit git history keeps the full original).

| D7 | Progress-aware watchdog: N minutes of tool-event silence before kill | 15 min. The eval runners stay as they are in v2: no change to `run-eval-v4/v5/v6.sh`; the DR2-max 1800s re-run fix is deferred (noted in AUTONOMOUS-RUN.md §5). The progress-aware watchdog applies to autonomous supervisor runs only | §4 |

> Extracted from dev-workflow-kit `docs/history/2026-11-25-workflow-v2-proposal.md`, commit 3f68e82578fd4da2c8d58126539a612f6f2e49b7 (kit git history keeps the full original).

| D10 | Confinement for headless runs (G12): sandbox-exec per run (run-eval-v6 pattern, macOS only) or HOME/TMPDIR isolation plus git shim | Sandbox-exec for autonomous runs on darwin; HOME/TMPDIR isolation as the portable fallback; the git shim is advisory, not a boundary | G12, §8 |

> Extracted from dev-workflow-kit `docs/history/2026-11-25-workflow-v2-proposal.md`, commit 3f68e82578fd4da2c8d58126539a612f6f2e49b7 (kit git history keeps the full original).

  check: `ai-model-bench:preflight.sh` live-session guard, keyed on `--title-fragment`.

> Extracted from dev-workflow-kit `docs/history/2026-11-25-workflow-v2-proposal.md`, commit 3f68e82578fd4da2c8d58126539a612f6f2e49b7 (kit git history keeps the full original).

- Verdict (2026-11-25 evening, owner): "plus on mesure et optimise, moins j'ai de résultats".
  Audit agrees: the bench optimizes $/task on small fixtures (the cheap seats are saturated)
  while the owner's attention went to supervising long-horizon work the kit never measured. G11
  (delivery rate, re-run tax and owner interventions as seat criteria) added to this proposal;
  G8 (autonomy bench) promoted from optional to v2 priority and funded (D5).

