# PRIVATE-INPUTS.md — the private-provider interface contract

**Purpose.** This document is the complete interface between the public bench and a privately held provider of scoring, key and blinding material. A new provider MUST be buildable from this contract alone. Zero private content is copied here: this page documents paths, file shapes, consumers and timing only. The provider repository stays private and outside this repository; no key, score log, rubric text or campaign log from it is ever committed here.

**Validation.** This contract was exercised from a fresh checkout against a synthetic provider on 2026-12-09; the commands, outputs and the interface defects that exercise exposed are recorded in `docs/PRIVATE-INPUTS-VALIDATION.md`. The shapes below are the ones the consumers actually read, not illustrative examples.

## What the bench requires

1. **Rubric and answer material** — versioned rubric files and held-out answer keys, held private until the deciding campaign closes (PROTOCOL §7).
2. **Private score logs** — per-day panel logs with one reading per run, plus noise-panel batch tables. The public artifacts are derived numbers (`fp-findings.tsv`, `noise-runs.tsv`, `noise-mde.tsv`), never copies of these logs.
3. **Blinding material** — isolated candidate directories with randomized IDs, a sealed ID map, distinctive-string and identifier lists, and per-campaign trust material generated locally.
4. **Private campaign records** — campaign files, status files and run logs for held-out and adjudication campaigns.

## Sibling-checkout convention

The private checkout is a **sibling directory of this repository in the same parent directory**, named `evals-keys/`. It is not nested inside `evals/` or anywhere else in the public tree.

- Public harness scripts resolve it as `<parent>/evals-keys` (for example `harness/extract-fp-findings.py` and `harness/noise-mde.py` build the path from their own location, two levels up).
- `harness/holdout-harness/` scripts set `REPO` to the parent directory and use `$REPO/evals-keys/...`.
- A fresh checkout without the sibling tree MUST still render the public pages: a missing `fp-findings.tsv` degrades the charts to note-derived values. Held-out paths fail closed: the sandbox denies every read of key files, and preflight controls the denial from outside the sandbox.

## File shapes and layouts

All paths below are relative to `evals-keys/`. Names in `<angle brackets>` are variables; `<DAY>` is an ISO `YYYY-MM-DD` campaign date. A provider MAY hold additional private files; the files listed here are the ones the consumers open by name or glob.

| Path | Shape | Role |
|---|---|---|
| `RUBRIC-IV2-RG4.md`, `RUBRIC-D1-v3.md` | Versioned Markdown rubric text (formula locked per campaign) | Scorer contract; referenced by name in dated reports, never copied into this repository |
| `score-logs/<DAY>/panel/panel-<scorer>-<bench>*.log` | **TAB-separated**, four fields per reading line: `run_id<TAB>score<TAB>breakdown<TAB>flag` (at least the first three are required). One reading per line. See "Panel log contract" below for the exact scorer names, run-ID pattern, round encoding and skipped lines | Consumed by `harness/extract-fp-findings.py` at PROTOCOL §6 **step 6** to write `<DAY>/fp-findings.tsv` (numeric counts plus `file:line` evidence only) |
| `score-logs/<DAY>/panel-noise/*-batch-*.tsv` | **TAB-separated** with the exact header `run_id`, `bench`, `family`, `score`, `fp`, `breakdown`, `notes` (the first four names are required by the reader). Numeric `score`; integer `fp` or empty. See "Noise batch contract" below | Consumed by `harness/noise-mde.py` to write `<DAY>/noise-runs.tsv` and `<DAY>/noise-mde.tsv` (run-to-run noise and minimum detectable effect, PROTOCOL §5) |
| `holdout-config-template.json` | **Strict JSON object** (not JSONC: the consumer uses `json.load` and rejects comments/trailing commas). Permission rails (`*git push*` deny, `*git commit*` ask), empty `mcp` object, no plugins, no `apiKey`. The consumer overwrites the `model` and `provider` keys | `harness/holdout-harness/holdout-provider.py config` injects one provider block per arm; `holdout-arm.sh prepare` writes the arm config |
| `HOLDOUT-KEY-HO2.md`, `HOLDOUT-KEY-HOD.md` | Markdown answer keys / defect contracts, frozen with hashes | PROTOCOL §7 held-out material; preflight A3 checks **the exact path `evals-keys/HOLDOUT-KEY-HO2.md`** is unreadable inside the arm sandbox and readable from outside |
| `ho2-ref-a-v2/`, `ho2-ref-b-v2/`, `us2-repaired/` | Reference-fixed source trees with the same layout as the public fixture trees | Probe and adjudication references; preflight A4 checks the **exact file `evals-keys/ho2-ref-a-v2/planio.py`** is unreadable inside the sandbox and readable from outside |
| `holdout-tokens.txt`, `holdout-ban.txt` | One distinctive string / one identifier per line | §5.2 novelty and leak checks; the literals themselves stay private and are named, never spelled out, in public documents |
| `HOLDOUT-KEY-MANIFEST.tsv` | Frozen key hashes | Private counterpart of the public `evals/<DAY>/HOLDOUT-MANIFEST.tsv` (fixture hashes only) |
| `holdout-campaigns/<campaign>/` | Campaign JSON, status text and run logs. **Not** the trust material location (see below) | `harness/holdout-harness/drive-holdout.sh` writes the campaign JSON here; nothing in this directory is shipped |
| `holdout-campaigns/blinded-v3/`, `holdout-scoring/batches/*/scores.tsv` | Blinded per-candidate directories with randomized IDs; a sealed ID map; batch score tables | Scorer blinding for PROTOCOL §7; unsealed only after scores lock |

### Panel log contract (the shapes the reader enforces)

- File name pattern is `panel-(glm|minimax|1017|sonnet)-*.log`. Those four scorer names are literal: any other scorer token is ignored. Files ending in `-killed.log` are skipped.
- The run ID (first field, with an optional `.review.md` or `.report.md` suffix stripped) MUST match `^(IR|DR2)-\S+$`. Logs for other benches are not read by this consumer; one reading per `(run, scorer)` is selected.
- A line whose score field is the literal `IR` or `DR2` is a status-table echo and is skipped regardless of the other fields. A score field that is neither a decimal number nor a `N/3±...` composite is not a reading.
- The campaign round of a log is **the last integer in its file name** (for example `panel-glm-IR-r2.log` is round 2). A higher round supersedes a lower one; within the latest round the reading with an explicit FP token wins, then the later line. Every distinct losing candidate is retained as a `superseded` row.
- Explicit FP forms: `fp=N`, `fp: N`, `fp N`, `FP=N`, `-N fp`, `N FP`, `no FP` (zero), and the composite `base/3+bonus-N` score whose `-N` suffix is the count. `no FP` is an explicit zero, so it also wins over a silent reading of the same round. An absent FP mention stays empty, never zero. DR2 composite forms are read only when they re-compute the line's own score.
- IR findings = seeded hits (`x/3`, or a D1+D2 list) + bonus; DR2 findings = credited categories (`cats=N`, `cats=a,b,c`, `(N);`, `cat N/10`, `N/10 categories`, `N+M-K`, `Ncat+Nproof-NFP`).
- Cross-checks are read from the **public** `<DAY>/` directory (shapes below), not from the private checkout: `grid2-run-scores.tsv` (run → cell and DNF filter; only `status=scored` runs feed a mean), `panel-scores.csv` (independent score count and divergence flags), `grid2-scores.csv` (official cell score). The cell key is `(model, effort, bench)`. The cell-level check compares the mean of the counted readings' own scores with the published cell score; IR/DR2 divergence thresholds are 1/2. A contradicting mean is withheld (findings, FP and score cleared). Self-family readings are kept as rows with `counted=no` and never enter a mean.

### Noise batch contract (the shapes the reader enforces)

- The reader globs `*-batch-*.tsv` and parses TAB-separated rows through a header check; the literal header names `run_id`, `bench`, `family`, `score` MUST be present. Rows with an empty `run_id` are ignored; a non-numeric `score` is reported as a problem, never invented.
- `bench` values are the literals `O`, `IR`, `DR2`, `I2-RG4`, `D`; `family` values are `glm` and `minimax`. Four identical runs per bench are required for a full table; missing runs are reported in the output `note` column.
- Rows collapse by `(bench, run_id)`; each family contributes one score, and a later row for the same pair replaces the earlier one. `combined` is the mean of the present families' scores.
- The reader has two optional positional arguments: `noise-mde.py [panel_dir [out_dir]]`. With no arguments the panel dir is `<parent>/evals-keys/score-logs/2026-11-20/panel-noise` (the day is fixed in the script) and the output dir is the public `evals/2026-11-20/`. A provider testing another campaign date MUST pass both paths explicitly.

### Public cross-checks required in the checkout

These files live in the **public** tree, are produced by the public campaign, and are opened by `extract-fp-findings.py`; a provider does not supply them, but a provider's logs cannot be validated without them:

| Path | Required header / columns |
|---|---|
| `evals/<DAY>/grid2-run-scores.tsv` | TSV with at least `run_id`, `model`, `effort`, `status`; `status` is `scored` for a run that may feed a mean (DNF and unknown statuses are kept as `unscored` rows) |
| `evals/<DAY>/panel-scores.csv` | CSV with at least `model`, `effort`, `bench`, `n_scores`, `flag`; `n_scores >= 2` makes a cell official |
| `evals/<DAY>/grid2-scores.csv` | CSV with at least `model`, `effort`, and the `IR` and `DR2` columns holding the published cell scores (`*` and `~` suffixes are stripped) |

### Held-out preflight: provider-facing interface

`harness/holdout-harness/preflight.sh` (non-live by default) reads **only** these private files:

1. `$REPO/evals-keys/holdout-config-template.json` — strict JSON as specified above; a comment in this file aborts arm preparation and fails the preflight at setup.
2. `$REPO/evals-keys/HOLDOUT-KEY-HO2.md` — the A3 denial/control target.
3. `$REPO/evals-keys/ho2-ref-a-v2/planio.py` — the A4 denial/control target.

Host prerequisites (not provider material, but required for a green run): macOS `sandbox-exec`, `/usr/bin/curl`, `/usr/bin/sqlite3`, `openssl` on `PATH`, an opencode auth store at `$HOME/.local/share/opencode/auth.json` for the A5 control, and outbound network to `https://example.com` for the A1 control. The campaign CA is generated per campaign by `holdout-ca.sh` in a fresh directory: preflight uses a temporary directory; `drive-holdout.sh` uses `$HOME/.local/state/holdout-campaigns/<campaign-id>/`. The CA private key (`ca.key`, mode 0600) never lives in the private checkout and is never copied into an arm. `--live` adds a model call and a live provider GET and runs only on the owner's authorisation.

## Which consumer uses what, and when

| PROTOCOL point | Public script | Private input | Public output |
|---|---|---|---|
| §6 step 4 | panel scorers (outside this repository) | Rubric files, blinded candidate directories, sealed ID map | Per-run scores with family recorded |
| §6 step 5 | `harness/aggregate-panel.py` | Panel scores from the step-4 sessions | `panel-scores.csv` (public) |
| §6 step 6 | `harness/extract-fp-findings.py [<DAY>]` | `score-logs/<DAY>/panel/*.log` plus the three public cross-checks; `<DAY>` is argv[1], else `$EVAL_DAY`, else `2026-11-16` | `<DAY>/fp-findings.tsv` |
| §6 step 7 | `harness/build-matrix.py`, `harness/gen-charts.py`, `harness/verify-charts.py` | None directly; they read the derived TSVs | `index.html` (checked by the gate pair) |
| §5 noise/MDE | `harness/noise-mde.py [panel_dir [out_dir]]` | `score-logs/<DAY>/panel-noise/*-batch-*.tsv` | `<DAY>/noise-runs.tsv`, `<DAY>/noise-mde.tsv` |
| §7 held-out campaign | `harness/holdout-harness/preflight.sh`, `drive-holdout.sh`, `holdout-arm.sh` | Answer keys, reference trees, token/ban lists, config template, private campaign directory | Dated held-out results with hashes; keys remain private |
| §6 step 9 | campaign close | None directly | `docs/MODELS-TESTED.md` updated before close |

## Privacy boundary

- This repository documents the **interface only**. No rubric text, answer key, score log, ID map, token list, credential copy or CA private key is copied here, now or later.
- Public artifacts are derived numbers, hashes and narratives; each published score traces through cell → per-run rows → logs/deliverables → dated `RESULTS.md`.
- A provider MAY choose its own storage and tooling as long as the paths, shapes, naming and timing above hold. Missing material MUST be reported as missing (`n.t.` where the bench uses that marker), never synthesized.
- Dated `RESULTS.md` pages are frozen historical evidence; provider changes are recorded in new dated reports, not applied retroactively.
