# INPROGRESS — ai-model-bench

One active item at a time. Campaigns are human-launched: this slot MUST name the owner's go before a campaign is called active.

## Active

**No campaign in progress.** No owner go, no launch, no spend.

## Template (copy into Active only after the owner launches a campaign)

- **Active campaign:** `<stem>.json` — date `YYYY-MM-DD` — owner go: `<when, and exactly what was authorized>`
- **Steps** (mirror `docs/PROTOCOL.md` §6; a failing step stops the campaign):
  1. Write the campaign file: arms, per-arm `cap`, `budget_usd`.
  2. `--self-check`, then launch; outputs `<stem>.status.txt` and `<stem>.logs/`; a missing final report is a DNF re-run, never a scored 0.
  3. `harness/build-ops.py` → `<DAY>/run-ops.tsv`.
  4. Panel scoring; no family scores its own runs; record the blinding limits.
  5. `harness/aggregate-panel.py` → panel scores.
  6. `harness/extract-fp-findings.py` → `<DAY>/fp-findings.tsv` (private score logs required; see `docs/PRIVATE-INPUTS.md`).
  7. `harness/build-matrix.py` + `harness/gen-charts.py` + `harness/verify-charts.py` (must print OK).
  8. `RESULTS.md` + the ledger fold (`harness/extract-runs.py`).
  9. Update `docs/MODELS-TESTED.md` before close; `harness/check-registry.py` MUST pass.
  10. Close when superseded: append the closing line to the status file and keep the campaign file as the record.
  11. Commit or push only on the owner's explicit go, one authorization per push.
- **Budget:** owner cap `$X`; spent `$Y` as of `YYYY-MM-DD`; NEVER exceed it; no raise without a new go.
- **Next action:** the single step to be taken next, with its gate.
