> Extracted from dev-workflow-kit `docs/plans/workflow-v2.1.md`, commit 3f68e82578fd4da2c8d58126539a612f6f2e49b7 (kit git history keeps the full original).

- *Model: `gemini-4-argon` (high), PROVISIONAL until the next catchup campaign.* Reasons:
  (1) its measured strength is DR2 9.5, multi-run (`ai-model-bench:gen-charts.py:714`) — design
  critique, the bench closest to judging a contested claim against a contract; qwen's
  RG4 14 is a code-generation score and its other benches show 0-7.5 run variance at
  ~$1/task (`ai-model-bench:gen-charts.py:714`); (2) gemini reviews nowhere on the code
  ladder and only once on the design ladder, so the per-dispute check excludes the
  fewest pairs — qwen would be excluded on every `deep-review`-level dispute, gemini only
  on `alt-design-review`-level ones (both rare, but code disputes dominate volume);
  (3) a rung "almost never pulled" must be stable, not top-scoring. `[ASSUMPTION: argon's
  per-ruling price on an ~8K packet is not in the repo; the `$0.50` cap is set from its
  DR2-class seat price and is re-measured at the first catchup.]` Confirmation rule
  (D-A20, ruled): at each catchup campaign the seat is confirmed or reseated on DR2 + a
  measured per-packet price; no dedicated arbitration bench. When inadmissible, the
  dispute always goes to the human — no second-choice arbiter (D-A21, ruled).

> Extracted from dev-workflow-kit `docs/plans/workflow-v2.1.md`, commit 3f68e82578fd4da2c8d58126539a612f6f2e49b7 (kit git history keeps the full original).

"source": "<catalog/url>", "checked": "<date>"} }`. The table is refreshed at each catchup
campaign, alongside the PRICE-FRESHNESS check the eval runner already enforces
(`ai-model-bench:run-campaign.py:291-301`, fail-closed on a missing catalog price); `--doctor`
warns when `checked` is older than the last catchup `[ASSUMPTION: "catchup date" =
newest `ai-model-bench:<date>/` directory]`.

> Extracted from dev-workflow-kit `docs/plans/workflow-v2.1.md`, commit 3f68e82578fd4da2c8d58126539a612f6f2e49b7 (kit git history keeps the full original).

| `deep` | opus-5.5 | seat exists (`ai-model-bench:gen-charts.py:51`), no roster file | **promote to the roster**, prompt for J1/J3 (J2 → `arbiter`) |

> Extracted from dev-workflow-kit `docs/plans/workflow-v2.1.md`, commit 3f68e82578fd4da2c8d58126539a612f6f2e49b7 (kit git history keeps the full original).

(orphan removal). **ai-model-bench:** (evals-owned, scheduled in the same release so leaderboard and
roster agree):
- Live scripts carrying old rung names (`grep -c alternative`): `ai-model-bench:reasons.py` (14),
  `ai-model-bench:gen-charts.py` (10, incl. the hard-coded seat table `:708-724` and SEATS `:51`),
  `ai-model-bench:build-matrix.py` (1). These are renamed. `[DISSENT, partial on M10]`
  `ai-model-bench:verify-charts.py` has no rung-name hit (`grep -c "strong-\|cheap-"` → 0); it is
  not on the list.
- Dated campaign files (`ai-model-bench:<date>/**`, incl. `2026-11-21/ab/*.py`) and their RESULTS
  keep the original names — they are history.
- Display-name map: `gen-charts.py` reads `roster/models.json` `renamed` so historical cells
  render as "`alt-review` (was `strong-review-alternative`)"; the leaderboard is republished
  on every push (`619f45b`), so the map must land with the rename commit.

> Extracted from dev-workflow-kit `docs/plans/workflow-v2.1.md`, commit 3f68e82578fd4da2c8d58126539a612f6f2e49b7 (kit git history keeps the full original).

| Eval readers | `ai-model-bench:` (own map; `EVALS.md` moves to `ai-model-bench:RESULTS.md` in P3, D-A14) | yes |

> Extracted from dev-workflow-kit `docs/plans/workflow-v2.1.md`, commit 3f68e82578fd4da2c8d58126539a612f6f2e49b7 (kit git history keeps the full original).

| `EVALS.md` | → `ai-model-bench:RESULTS.md` in the P3 evals rename (D-A14, ruled); references to update: `ai-model-bench:README.md:57`, `:73` (relative path) and `:35` (by name) `[DISSENT, partial on m17: :35 is a by-name reference a move also breaks]` | P3 / evals |

> Extracted from dev-workflow-kit `docs/plans/workflow-v2.1.md`, commit 3f68e82578fd4da2c8d58126539a612f6f2e49b7 (kit git history keeps the full original).

| D-A14 | **RULED:** `EVALS.md` → `ai-model-bench:RESULTS.md` with the P3 evals rename | — |

> Extracted from dev-workflow-kit `docs/plans/workflow-v2.1.md`, commit 3f68e82578fd4da2c8d58126539a612f6f2e49b7 (kit git history keeps the full original).

| D-A20 | **RULED:** arbiter confirmed/reseated at each catchup on DR2 + measured per-packet price | — |

> Extracted from dev-workflow-kit `docs/plans/workflow-v2.1.md`, commit 3f68e82578fd4da2c8d58126539a612f6f2e49b7 (kit git history keeps the full original).

| Arbiter per-ruling price (the `$0.50` cap) and gemini-argon fit | `[ASSUMPTION]`, provisional seat | first catchup campaign (D-A20 rule) |
| Price-table freshness rule ("catchup date" = newest `ai-model-bench:<date>/`) | `[ASSUMPTION]` | P1 item 7, with `--doctor` |

> Extracted from dev-workflow-kit `docs/plans/workflow-v2.1.md`, commit 3f68e82578fd4da2c8d58126539a612f6f2e49b7 (kit git history keeps the full original).

| V2 D9 — delivery floor for seat promotion | evals track (out of workflow scope) | next catchup campaign; the workflow only consumes the seat result |

> Extracted from dev-workflow-kit `docs/plans/workflow-v2.1.md`, commit 3f68e82578fd4da2c8d58126539a612f6f2e49b7 (kit git history keeps the full original).

| M10 evals rename surface | accepted; partial correction: `verify-charts.py` has no hit, `build-matrix.py` does | §4.2 |

> Extracted from dev-workflow-kit `docs/plans/workflow-v2.1.md`, commit 3f68e82578fd4da2c8d58126539a612f6f2e49b7 (kit git history keeps the full original).

| m17 EVALS.md citation | fixed, partial dissent (`:35` is a by-name reference) | §5A.2 |

