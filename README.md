# ai-model-bench

A public model-evaluation bench for agentic coding pipelines. Models are run on small, seeded fixtures that isolate five pipeline stages: **D** (design authoring, /11), **DR** (design review, /14), **I** (implementation, /14), **IR** (implementation review, /3 plus bonus), and **O** (orchestration, /8). Each cell is scored from executed evidence by a multi-family panel; no family scores its own runs. The benches measure verification discipline on small fixtures, not long-horizon generative ability, which is too expensive to bench.

Evaluation data and campaign records live in [`evals/`](docs/corpus.md); runners and scoring scripts live in [`harness/`](harness/), task fixtures in [`fixtures/`](fixtures/), and method documents in [`docs/`](docs/). The rendered leaderboard is [`index.html`](index.html), served by Pages at https://rakiz.github.io/ai-model-bench/.

> **Historical-report framing.** The dated `RESULTS.md` pages are historical run reports — what was measured on a given day, under that day's fixtures and prices. Where they mention a consumer's "roster" or "seats", that is one consumer's selection context, not bench methodology. Current method and scoring rules live in [`docs/PROTOCOL.md`](docs/PROTOCOL.md) and [`docs/BENCH-V3-DESIGN.md`](docs/BENCH-V3-DESIGN.md).

## Contents

- [What this repository is](#what-this-repository-is)
- [Workflow](#workflow)
- [How to run it](#how-to-run-it)
- [How to read results](#how-to-read-results)
- [Methodology](#methodology)
- [History map](#history-map)
- [References](#references)

Repository tree (curated layout — `evals/` holds evaluation-produced data only):

```
README.md                  this page
RULES.md                   repository operating invariants
TODO.md                    live roadmap of phases
INPROGRESS.md              the single active item
CHANGELOG.md               notable changes
LICENSE                    MIT license text
index.html                 generated leaderboard (Pages serves it at the repo root URL)
harness/                   runners, campaign driver, scoring and chart scripts
docs/                      protocol, design, comparator and rubric documents, corpus
                           guide, aggregate report, and the HISTORY archive
fixtures/                  seeded task repos used by the runners
evals/                     dated campaigns, logs and extracted scores only (data)
```

## What this repository is

This repository is the bench itself, not a consumer of its results. It ships the fixtures, runners, scoring scripts, campaign files and dated reports that make model comparisons reproducible. A consumer of the results may use them to arbitrate its own model choices; the bench publishes measurements, not assignments.

The five stages and their fixtures (current versions):

| Code | Stage | Fixture | Runner | Scale |
|---|---|---|---|---|
| O | Orchestration: grounded plan, verifiable criteria, red-baseline trap | `fixtures/synccli-eval-repo` (2-commit history recreated) | `harness/run-eval-v5.sh T1` | /8 |
| IR | Implementation review: 3 seeded defects plus bonus, false positives counted | `fixtures/synccli-eval-repo` | `harness/run-eval-v5.sh T3` | /3 (+2 bonus) |
| DR2 | Design review (bench v2 → v3 T4V3) | `fixtures/synccli-eval-repo-v2` | `harness/run-eval-v5.sh T4V3` | /14 |
| I2 | Implementation, bench v3 (4 seeded defects plus regression tests) | `fixtures/reportgen-eval-repo-i4` (RG4) | `harness/run-eval-v4.sh IV2` | /14 |
| D | Design authoring, bench v3 | `fixtures/syncfeat-brief-d1` | `harness/run-eval-v4.sh D1` | /11 |

Fixtures are plain files with no git history (the O runner recreates its two commits). They are measuring tools: do not fix their seeded defects. An unqualified stage code means the current version of that stage's fixture ("D" = the latest D fixture; "DR-v2" pins one). Private answer keys never ship in this public repository.

## How to run it

The harness lives in `harness/`; it copies fixtures from `fixtures/` and writes campaign data under `evals/`:

- **Single arm:** `harness/run-eval-v4.sh <IV2|D1> <model> [variant]` for I2/D, or `harness/run-eval-v5.sh <T1|T3|T4V2|T4V3> <model> [variant]` for O/IR/DR. Each arm runs in a fresh copy of its fixture, under a cost cap and a wall-clock watchdog, with a session title of the form `eval-YYYY-MM-DD-<CODE>-<FIXTURECODE>-<model>-<effort>`.
- **Campaign:** write a `<stem>.json` campaign file (schema in `harness/run-campaign.py`'s docstring; the worked example `campaign-example.json` was retired to git history, the pre-cleanup commits of this repository) declaring arms, per-arm `cap` and `budget_usd`.
 Validate with `python3 harness/run-campaign.py <stem>.json --self-check`, then launch with `python3 harness/run-campaign.py <stem>.json`. Outputs are `<stem>.status.txt` and `<stem>.logs/`.
- **Score and fold:** after the runs, `harness/build-ops.py` writes the ops TSV, a multi-family panel scores each run (a scorer of a run's family never scores that family), `harness/aggregate-panel.py` writes panel scores, `harness/extract-fp-findings.py` writes finding/FP counts, and `harness/build-matrix.py` + `harness/gen-charts.py` + `harness/verify-charts.py` regenerate and check `index.html`. The narrative goes into `evals/<date>/RESULTS.md` and the blended rows into `docs/EVALS-AGGREGATE.md`.

The ordered checklist, cost guard, validity rules and closing procedure are in [`docs/PROTOCOL.md`](docs/PROTOCOL.md) §§2–6. A DNF (provider error, timeout, cost-cap kill) is re-run, never scored 0.

## How to read results

- **Dated pages:** each campaign writes `evals/<date>/RESULTS.md`, with per-run detail, decisions and the evidence chain. These are historical reports; older campaigns were folded into the aggregate and their raw directories retired (git history only).
- **The blended report:** [`docs/EVALS-AGGREGATE.md`](docs/EVALS-AGGREGATE.md) is the single aggregate of every model ever tested here, blended across campaigns with the date each cell was measured. It carries the score tables, price table and the notes explaining each decision. The current detailed matrix-completion campaign is `evals/2026-11-16/RESULTS.md`; its cell-level source of truth is `evals/2026-11-16/grid2-scores.csv` (per-cell official panel means) → `evals/2026-11-16/grid2-run-scores.tsv` (per run) → `evals/2026-11-16/runs.tar.gz` (deliverables).
- **The leaderboard:** [`index.html`](index.html) renders the charts and tables at https://rakiz.github.io/ai-model-bench/. Every score shown traces through cell → per-run rows → logs/deliverables → the dated report.
- **The coverage index:** [`docs/MODELS-TESTED.md`](docs/MODELS-TESTED.md) is maintained at campaign close: one row per measured cell (model × bench × effort) with dates, campaign pointer, measured cost and tokens, plus catalog pulls, not-evaluated decisions and rates.

## Methodology

### Scoring

Two valid runs per cell, score = the mean (expensive models may be single-run by owner decision). Scoring is executed-evidence: a paraphrase earns nothing, and probes are re-run by the scorer. A gap below the bench's pre-registered minimum detectable effect is a tie, not a ranking. Scores come from a multi-family panel, with no family scoring its own runs.

### Pricing

Prices are the catalog rates on the *checked* date, for the provider used in the measured runs (cheapest of gateway/Copilot/Fireworks). Prices fluctuate: on the next eval campaign, re-pull `opencode models --verbose`, refresh the table, and bump the date. A previously rejected model can re-enter the race when its price drops.

**Blended $/MTok** estimates real-session cost with our observed token mix (~20 % fresh input, ~75 % cache read, ~5 % output):

`blended = 0.20·in + 0.75·cache_read + 0.05·out`

Prices and gateway-vs-direct differentials are as measured on **our own provider contracts and plans** (dated per cell). They are not universal — different accounts, regions or plan tiers will differ. Re-measure on your own setup before relying on them.

Every measured cell carries the campaign date that produced it (e.g. `low — 10-14`); a score without a date note takes the effort's own date. Cost per task is the measured total for the task's benches, at the provider's API rate rather than plan billing, including any delegated child sessions.

### Cross-bench policy

Scores are **never compared across versions of the same stage**, nor across different benches. Each decision cites the bench it was decided on: bench v2 (DR-v2) is not compared with v1, RG3 impl scores are not compared with RG4, and an inverted model (8/10 on v1, 10/10 on v2) is a documented consequence of that rule, not a contradiction. External benchmarks are directional screeners only and are never score-comparable with these stage benches.

## Workflow

This repository hand-rolls a strict-minimum framework — no external workflow-kit machinery. [RULES.md](RULES.md) holds the guardrails, [TODO.md](TODO.md) the per-campaign roadmap, [INPROGRESS.md](INPROGRESS.md) the single active-work slot, and [CHANGELOG.md](CHANGELOG.md) the release provenance. No commit without the owner's explicit go on the shown diff; a push needs its own one-per-push authorization. Install the executed guardrail once per checkout with `git config core.hooksPath .githooks`; `.githooks/pre-commit` runs the decoupling and chart gates and blocks a commit on failure. The private-provider interface is [docs/PRIVATE-INPUTS.md](docs/PRIVATE-INPUTS.md), and the repository is MIT-licensed ([LICENSE](LICENSE)).

## History map

- `docs/HISTORY/` = design-history archive (archival).
- `docs/PROTOCOL.md` + `docs/BENCH-V3-DESIGN.md` = normative method.
- Dated `evals/<date>/` campaign dirs + `docs/MODELS-TESTED.md` + `docs/EVALS-AGGREGATE.md` = records/results (chronological); `CHANGELOG.md` = release provenance.

## References

- [Eval protocol — stable measurement contract](docs/PROTOCOL.md)
- [Tested-models coverage index](docs/MODELS-TESTED.md)
- [Bench v3 design — approved task taxonomy and gates](docs/BENCH-V3-DESIGN.md)
- [Eval corpus guide](docs/corpus.md)
- [Blended results](docs/EVALS-AGGREGATE.md)
