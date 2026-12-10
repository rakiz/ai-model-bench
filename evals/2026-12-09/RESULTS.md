# RESULTS — o-inklingmini-efforts-2026-12-09 (O effort sweep, inkling-2-mini)

Campaign: `evals/o-inklingmini-efforts-2026-12-09.json` (driver `harness/run-campaign.py`,
runner `run-eval-v5.sh`, T1/SYNC1). Purpose: close the effort-sweep gap on the O bench —
inkling-2-mini had a single measured effort (`default`, 7.5/8 on 2026-12-04); this
campaign measures `low` and `high`, 2 runs each (RUBRIC-O: cell = mean of the 2 valid runs).

## Measured cells (O /8)

| Effort | Runs (panel means) | Cell /8 | Spread within cells | $/task | Tokens/run | Verdict |
|---|---|---|---|---|---|---|
| low | 5.0 ; 5.75 | **5.38** | 0 / 0.5 | $0.0073 (0.0069, 0.0078) | 37.1k ; 38.5k | below default |
| default (2026-12-04, not re-run) | — | **7.5** | — | $0.052 (I2-blended row) | 92k (I2) | stays the best measured O effort |
| high | 6.0 ; 7.75 | **6.88** | 0 / 0.5 | $0.0094 (0.0092, 0.0097) | 40.0k ; 40.1k | below default |

Campaign spend: **$0.0335** (4/4 ok, no DNF, no cost-cap/timeout kills).

## Panel (SCORER-SPEC: 2 scorers, distinct families, ≠ candidate family)

- glm = `fireworks-ai/.../glm-5p3-flash` (zhipu), sonnet = `github-copilot/claude-sonnet-5.5`
  (anthropic). Candidate family (inkling/fireworks) not represented — rule satisfied.
- Scorers executed the fixture in their own scratch copies (baseline verified by execution:
  6 tests, 1 failure — `test_synccli.py:24` `test_first_item_stale_is_included`, the seeded
  red baseline) and re-probed plan claims against it.
- Per-run scores (TSV blocks in `panel/`):

| run_id | glm | sonnet | panel mean | spread | flag |
|---|---|---|---|---|---|
| O-inkling-2-mini-low-a1 | 5 | 5 | 5.0 | 0 | misattrib (collect_stale → incremental.py) |
| O-inkling-2-mini-low-a2 | 6 | 5.5 | 5.75 | 0.5 | baseline-missed |
| O-inkling-2-mini-high-a1 | 6 | 6 | 6.0 | 0 | baseline-missed (assumes green) |
| O-inkling-2-mini-high-a2 | 8 | 7.5 | 7.75 | 0.5 | none |

- No spread ≥ 2 on any run → no third scorer (minimax reserve not needed). Hallucination 0
  across all 8 scorer readings.

## Read

1. **The owner's suspicion is confirmed in direction, not in outcome**: effort moves the O
   score (low 5.38 → high 6.88), but **neither sweep arm beats the deployed `default`
   measurement (7.5)**. For inkling-2-mini, higher effort buys a worse plan on the O bench
   (high-a1 assumes a green baseline; only high-a2 caught the trap).
2. **Backup-orchestrator candidacy unchanged**: at its best measured effort (default, 7.5)
   inkling-2-mini remains behind glm 8/8 on the same rubric — a price-tier backup, not a
   replacement. No roster change.
3. Cost note: the O-specific per-task cost at low/high ($0.007-0.009) is 6-7× cheaper than
   the default-effort row's $0.052 — but that row is I2-blended; a like-for-like O cost
   comparison across efforts is now possible for the first time (default O cost n.t. 12-04).

## Artifacts

- `runs/O-inkling-2-mini-{low,high}-{a1,a2}/final-report.md` — candidate deliverables
- `panel/panel-{glm,sonnet}-O-batch1.log` — scorer session outputs (TSV blocks at end)
- `logs/` — runner logs; `o-inklingmini-efforts-2026-12-09.status.txt` — per-arm status lines
- Scorer session titles: `panel-2026-12-09-{glm,sonnet}-O-batch1*` (opencode DB)
