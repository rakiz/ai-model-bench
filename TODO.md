# TODO — ai-model-bench

Live roadmap, maintained per campaign. Each phase has a demonstrable objective; a phase is ticked only when its objective is shown, not assumed. One active item at a time lives in `INPROGRESS.md`.

## Phase A — close the 2026-12-04 registry gaps

- [ ] Complete the 2026-12-04 `n.t.` rows in `docs/MODELS-TESTED.md` (runs and tokens from the campaign records). Objective: every cell with a traceable run count or token figure carries it; a genuinely untraced cell keeps `n.t.`, never an invented value. Proof: the registry diff plus `harness/check-registry.py`.

## Phase B — next-campaign validity (PROTOCOL §7)

- [ ] Pre-register held-out fixtures before the first arm: freeze the spec, keep answer keys private until close, rotate single-use fixtures per model generation, isolate the network. Proof: the frozen spec and manifest hashes in the dated campaign directory.
- [ ] Add scorer blinding: isolated per-candidate directories, vendor strings stripped, randomized IDs, unsealed only after scores lock. Proof: a sealed ID map and a leak check with zero hits.
- [ ] Run the smoke A/B before the held-out campaign: 5 tasks, 3 arms, a blind adjudicator and a pre-registered checklist. Proof: a dated A/B results page recording escaped defects, delivery, latency and total human cost.

## Phase C — private-inputs contract

- [ ] Validate `docs/PRIVATE-INPUTS.md` against a fresh checkout: build a private provider from the contract alone, then run `harness/extract-fp-findings.py`, `harness/noise-mde.py` and the holdout preflight against it. Proof: a dated validation note with the commands and their outputs.

## Phase D — publication

- [ ] LICENSE in place; Pages serves `index.html` from the repo root; the public repository is created under the bench name. Proof: the live Pages URL and repository URL recorded in `README.md`.
- [ ] The gate pair passes on a clean tree: `python3 harness/check-decoupling.py`, `python3 harness/verify-charts.py`, `bash .githooks/pre-commit`.
