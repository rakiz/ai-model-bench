# PRIVATE-INPUTS.md — the private-provider interface contract

**Purpose.** This document is the complete interface between the public bench and a privately held provider of scoring, key and blinding material. A new provider MUST be buildable from this contract alone. Zero private content is copied here: this page documents paths, file shapes, consumers and timing only. The provider repository stays private and outside this repository; no key, score log, rubric text or campaign log from it is ever committed here.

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

All paths below are relative to `evals-keys/`. Names in `<angle brackets>` are variables; `<DAY>` is an ISO `YYYY-MM-DD` campaign date.

| Path | Shape | Role |
|---|---|---|
| `RUBRIC-IV2-RG4.md`, `RUBRIC-D1-v3.md` | Versioned Markdown rubric text (formula locked per campaign) | Scorer contract; referenced by name in dated reports, never copied into this repository |
| `score-logs/<DAY>/panel/panel-<scorer>-<bench>*.log` | Plain text, one line per scored run: `run_id`, score, breakdown, flag. Status-table echoes (bench column `IR`/`DR2`) are skipped; `*-killed.log` files are skipped | Consumed by `harness/extract-fp-findings.py` at PROTOCOL §6 **step 6** to write `<DAY>/fp-findings.tsv` (numeric counts plus `file:line` evidence only) |
| `score-logs/<DAY>/panel-noise/*-batch-*.tsv` | TSV with header `run_id`, `bench`, `family`, `score`, `fp`, `breakdown`, `notes` | Consumed by `harness/noise-mde.py` to write `<DAY>/noise-runs.tsv` and `<DAY>/noise-mde.tsv` (run-to-run noise and minimum detectable effect, PROTOCOL §5) |
| `holdout-config-template.json` | JSONC agent config: permission rails (`*git push*` deny, `*git commit*` ask), empty MCP block, no plugins, no `apiKey` | `harness/holdout-harness/holdout-provider.py config` injects one provider block per arm; `holdout-arm.sh prepare` writes the arm config |
| `HOLDOUT-KEY-HO2.md`, `HOLDOUT-KEY-HOD.md` | Markdown answer keys / defect contracts, frozen with hashes | PROTOCOL §7 held-out material; preflight A3 checks they are unreadable inside the arm sandbox and readable from outside |
| `ho2-ref-a-v2/`, `ho2-ref-b-v2/`, `us2-repaired/` | Reference-fixed source trees with the same layout as the public fixture trees | Probe and adjudication references; preflight A4 checks a representative file is unreadable inside the sandbox |
| `holdout-tokens.txt`, `holdout-ban.txt` | One distinctive string / one identifier per line | §5.2 novelty and leak checks; the literals themselves stay private and are named, never spelled out, in public documents |
| `HOLDOUT-KEY-MANIFEST.tsv` | Frozen key hashes | Private counterpart of the public `evals/<DAY>/HOLDOUT-MANIFEST.tsv` (fixture hashes only) |
| `holdout-campaigns/<campaign>/` | Campaign JSON, status text, run logs and per-campaign `ca.key` (mode 0600) / `ca.pem` | `harness/holdout-harness/drive-holdout.sh` writes here; `holdout-ca.sh` generates the trust material locally; nothing in this directory is shipped |
| `holdout-campaigns/blinded-v3/`, `holdout-scoring/batches/*/scores.tsv` | Blinded per-candidate directories with randomized IDs; a sealed ID map; batch score tables | Scorer blinding for PROTOCOL §7; unsealed only after scores lock |

### Panel log reading rules (interface, not content)

`extract-fp-findings.py` accepts an explicit FP count only in these forms: `fp=N`, `fp N`, `FP=N`, `-N fp`, `N FP`, `no FP` (zero), or a composite `base/3+bonus-FP` score whose `-N` suffix is the count. An absent FP mention stays empty, never zero. One reading per `(run, scorer)` is selected by latest campaign round, then explicit FP token, then later line; distinct losing candidates are retained as superseded rows.

Cross-checks are read from the **public** `<DAY>/` directory: `grid2-run-scores.tsv` (run → cell and DNF filter), `panel-scores.csv` (independent score count and divergence flags), `grid2-scores.csv` (official cell score). A reading that contradicts the official cell score is withheld, never published. Self-family readings are kept as rows with `counted=no` and never enter a mean.

The noise reader requires the exact header above and reports malformed rows instead of inventing scores; four identical runs per bench, families `glm` and `minimax`, benches `O`, `IR`, `DR2`, `I2-RG4`, `D`.

## Which consumer uses what, and when

| PROTOCOL point | Public script | Private input | Public output |
|---|---|---|---|
| §6 step 4 | panel scorers (outside this repository) | Rubric files, blinded candidate directories, sealed ID map | Per-run scores with family recorded |
| §6 step 5 | `harness/aggregate-panel.py` | Panel scores from the step-4 sessions | `panel-scores.csv` (public) |
| §6 step 6 | `harness/extract-fp-findings.py` | `score-logs/<DAY>/panel/*.log` | `<DAY>/fp-findings.tsv` |
| §6 step 7 | `harness/build-matrix.py`, `harness/gen-charts.py`, `harness/verify-charts.py` | None directly; they read the derived TSVs | `index.html` (checked by the gate pair) |
| §5 noise/MDE | `harness/noise-mde.py` | `score-logs/<DAY>/panel-noise/*-batch-*.tsv` | `<DAY>/noise-runs.tsv`, `<DAY>/noise-mde.tsv` |
| §7 held-out campaign | `harness/holdout-harness/preflight.sh`, `drive-holdout.sh`, `holdout-arm.sh` | Answer keys, reference trees, token/ban lists, config template, private campaign directory | Dated held-out results with hashes; keys remain private |
| §6 step 9 | campaign close | None directly | `docs/MODELS-TESTED.md` updated before close |

## Privacy boundary

- This repository documents the **interface only**. No rubric text, answer key, score log, ID map, token list, credential copy or CA private key is copied here, now or later.
- Public artifacts are derived numbers, hashes and narratives; each published score traces through cell → per-run rows → logs/deliverables → dated `RESULTS.md`.
- A provider MAY choose its own storage and tooling as long as the paths, shapes, naming and timing above hold. Missing material MUST be reported as missing (`n.t.` where the bench uses that marker), never synthesized.
- Dated `RESULTS.md` pages are frozen historical evidence; provider changes are recorded in new dated reports, not applied retroactively.
