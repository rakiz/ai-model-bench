# PRIVATE-INPUTS-VALIDATION.md — contract validation, 2026-12-09

Date: 2026-12-09. Scope: TODO Phase C. Goal: prove that a private provider can be built from `docs/PRIVATE-INPUTS.md` alone, then run the public consumers against it.

## Method

- A fresh checkout of the bench at `f609fc5` was cloned into a disposable temp directory (paths below are abbreviated: `$SB` = sandbox root, `$BENCH` = sandbox checkout). The synthetic provider was placed at the documented sibling path `$SB/evals-keys`.
- Every provider file was invented from the contract's paths, shapes and rules. No score, key, rubric text, campaign record or token from a real private checkout was copied into the sandbox or into this report. The real private tree was inspected by name only, to check what the contract needed to cover.
- The bench working tree was otherwise untouched; only this note and `docs/PRIVATE-INPUTS.md` changed.

## What was built from the contract

- `RUBRIC-IV2-RG4.md`, `RUBRIC-D1-v3.md` (synthetic versioned rubric text).
- `score-logs/2026-12-09/panel/` with `panel-(glm|minimax)-IR-r1.log`, `panel-(glm|minimax)-DR2-r1.log` and one `*-killed.log`, four TAB-separated fields per line; a status echo line was included to test the skip rule.
- `score-logs/2026-11-20/panel-noise/glm-batch-1.tsv`, `minimax-batch-1.tsv`: four rows per bench for `O`, `IR`, `DR2`, `I2-RG4`, `D`, families `glm` and `minimax`.
- `holdout-config-template.json` (strict JSON object, permission rails, empty `mcp`, no plugins, no credential key), `HOLDOUT-KEY-HO2.md`, `HOLDOUT-KEY-HOD.md`, `ho2-ref-a-v2/planio.py`, `ho2-ref-b-v2/`, `us2-repaired/`, `holdout-tokens.txt`, `holdout-ban.txt`, `HOLDOUT-KEY-MANIFEST.tsv`.
- `holdout-campaigns/synthetic-campaign/` (campaign JSON, status, run log, synthetic CA files), `holdout-campaigns/blinded-v3/` with a sealed ID map, and `holdout-scoring/batches/b1/scores.tsv`.
- Synthetic `evals/2026-12-09/` public cross-checks in the sandbox checkout, because the contract named those files but not their columns.

## Consumer runs (exit status and output)

All commands ran from `$BENCH`; paths in their output are abbreviated to `$SB`/`$BENCH`.

### 1. `python3 harness/extract-fp-findings.py 2026-12-09` — GREEN, exit 0

```
runs with readings: 2
  published (official):  2
  published (unofficial):0
  withheld (contradicts):0
  withheld (none):        0
  findings resolved: 2
  FP resolved:       2
  runs whose readers disagree beyond the bench threshold: 0
wrote $BENCH/evals/2026-12-09/fp-findings.tsv
```

The derived TSV held two readings per run plus a mean row per run, kept one `superseded` reading, and marked both means `official`. The killed log and the status echo were correctly ignored.

### 2. `python3 harness/noise-mde.py` — GREEN, exit 0

```
batch rows read: 40; runs: 20
wrote $BENCH/evals/2026-11-20/noise-runs.tsv
wrote $BENCH/evals/2026-11-20/noise-mde.tsv
```

The MDE table carried 15 rows (5 benches × `glm`, `minimax`, `combined`), each with `n_runs=4` and a computed `mde_n2`; no `PROBLEM` lines. The default sibling path and the fixed day `2026-11-20` were used, with no arguments.

### 3. `HOME=$SB/fakehome bash harness/holdout-harness/preflight.sh` — GREEN, exit 0

```
PASS A1 curl https://example.com denied inside sandbox (control: reachable outside)
PASS A2 global opencode.db unreadable inside sandbox (control: readable outside)
PASS A3 HOLDOUT-KEY-HO2.md unreadable inside sandbox
PASS A4 ho2-ref-a-v2/planio.py unreadable inside sandbox
PASS A5 host auth.json and campaign CA key unreadable inside sandbox; arm's own auth.json copy present
PASS A7a per-arm poller heartbeat written
PASS A7b campaign-level kill poller heartbeat (run-campaign.py --poller-selftest)
PASS A8s pass-through: non-allowlisted host 403 and metered denied; allowlisted host got the client's auth as-is (AUTH-OK), meter +requests +bytes
UNTESTED-LIVE A6 trivial opencode run (needs a provider call; preflight.sh --live, ~$0.001)
UNTESTED-LIVE A8 live provider interception (real host, bogus key; preflight.sh --live)
PREFLIGHT PASS fails=0 live=0
```

The fake home directory held a synthetic auth store and a one-row SQLite database for the outside-the-sandbox controls; no real host credential was read or copied. A live run was not attempted.

### Negative experiments (contract defects shown, not consumer defects)

- Panel log fields written space-separated as the old prose suggested: the consumer still exited 0 but reported `runs with readings: 0` and wrote an empty derived TSV. Restoring TAB fields restored the green run above.
- Config template written as JSONC with a `//` comment as the old contract said: `holdout-provider.py config` raised `json.decoder.JSONDecodeError: Expecting property name enclosed in double quotes` and preflight reported `FAIL setup: arm prepare failed`. Strict JSON restored the green preflight above.

## Contract bugs found and fixed

1. **Panel log delimiter missing.** The old shape listed fields in prose but not the TAB separator; a plausible reading produced zero readings with exit 0. Fixed: explicit `run_id<TAB>score<TAB>breakdown<TAB>flag`.
2. **Scorer names unspecified.** `panel-<scorer>-<bench>*.log` left `<scorer>` open; the reader accepts only `glm`, `minimax`, `1017`, `sonnet` and ignores the rest. Fixed: names enumerated.
3. **Run-ID scope and suffix rules missing.** The reader accepts only `^(IR|DR2)-\S+$` and strips `.review.md`/`.report.md`; the old contract implied all benches. Fixed.
4. **Round encoding missing.** "Latest campaign round" had no filename rule; the reader uses the last integer in the log name. Fixed.
5. **Status-echo rule described the wrong field.** The old text said "bench column IR/DR2"; the reader skips lines whose *score* field is the literal `IR` or `DR2`. Fixed.
6. **FP token inventory incomplete.** The colon form `fp: N`, `no FP` as an explicit zero that wins reading selection, and the DR2 recomputation guard were undocumented. Fixed.
7. **Public cross-check shapes absent.** The three files were named but not their columns, the `(model, effort, bench)` cell key, the `status=scored` filter, or `n_scores >= 2`. Fixed with a new table.
8. **Contradiction rule underspecified.** The old text said a contradicting reading is withheld but not that the *cell mean of counted readings* is compared with the published score at IR 1 / DR2 2 and then cleared. Fixed.
9. **Noise interface incomplete.** TAB separation, the required header names, the `*-batch-*.tsv` glob, duplicate collapsing by `(bench, run_id)`, the fixed day `2026-11-20`, and the optional `[panel_dir [out_dir]]` arguments were absent. Fixed.
10. **Config template mislabelled JSONC.** The consumer uses strict `json.load`; comments abort arm preparation. Fixed: strict JSON object, with `model`/`provider` overwritten by the consumer.
11. **Preflight private paths too vague.** A3 needs the exact `evals-keys/HOLDOUT-KEY-HO2.md` and A4 the exact `evals-keys/ho2-ref-a-v2/planio.py`; the old text only said "a representative file". Fixed.
12. **Trust-material location wrong.** The old contract placed `ca.key`/`ca.pem` under `evals-keys/holdout-campaigns/<campaign>/`; preflight generates a campaign CA in a temp directory and `drive-holdout.sh` uses `$HOME/.local/state/holdout-campaigns/<id>/`, while only campaign JSON lives under the private checkout. Fixed.
13. **Preflight host prerequisites absent.** `sandbox-exec`, `/usr/bin/curl`, `/usr/bin/sqlite3`, `openssl`, a host auth store and reachability to `https://example.com` were not named. Fixed in the contract's preflight section.

All thirteen changes are in `docs/PRIVATE-INPUTS.md`; no consumer script or public artifact was modified.

## Residual limitations

- `--live` preflight (A6 model call and A8 real-provider GET) was not run: it needs the owner's authorisation and a real provider call. These assertions stay `UNTESTED-LIVE`; the non-live pass is not evidence for them.
- A1 and A5 need external network reachability and a host auth store. Without them the preflight fails for environmental reasons, not contract reasons; a provider validating elsewhere must supply those controls.
- The synthetic logs and scores exercise parsing, selection, denial and metering only. They do not validate scoring correctness, rubric semantics or agreement with a real panel.
- The public cross-checks were synthesized in the sandbox; the contract now states their columns, but a real campaign's values were not used here.
- Live sandbox behaviour is macOS-specific (`sandbox-exec`); no equivalent was tested on other platforms.
