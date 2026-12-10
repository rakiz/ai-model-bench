# Tested-models registry (ai-model-bench)

**The single coverage index**: one place to answer "was model X tested, when, at which effort, on which bench?". Table A has one row per measured cell (model × bench + version × effort), with the date(s) and campaign pointer that produced it; it is updated before campaign close (`docs/PROTOCOL.md` §6 step 9). The blended scores and verdict narratives stay in `docs/EVALS-AGGREGATE.md` — this registry is the coverage index and does not replace the aggregate. A bare bench code is never sufficient: cross-bench policy (`docs/PROTOCOL.md` §2 rule 3) forbids score comparisons across versions, so the bench column pins the version actually run — O (T1), IR (T3), DR2 (T4V2 or T4V3), I2 (IV2-RG3 or IV2-RG4), D (D1). `n.t.` means not traced, never an invented run count; dates are ISO YYYY-MM-DD. Cells from retired early campaign dirs point to `docs/EVALS-AGGREGATE.md` (where their numbers were folded). Cost/task ($) is the per-cell measured cost transcribed from `grid2-scores.csv` (`cost_per_task_est`, ranges kept), `grid2-costs.tsv`, `run-ops.tsv` (`cost_usd`, labelled per run where only per-run figures exist), `costs-1017.tsv`, `costs-m31.tsv`, `CATCHUP-RESULTS.md` §4, `2026-11-19/RESULTS.md` §7.2 and `EVALS-AGGREGATE.md`; Tokens/run (k) is the mean `tok_total` / 1000 over the cell's `run-ops.tsv` rows (DNF attempts included, noise-haiku and smoke runs excluded); where those rows cover only some of a cell's runs the value is annotated `N/M runs` (partial coverage — missing runs' tokens are never inferred). Both new columns are `n.t.` where no traceable figure exists; no cost is derived from prices. DNF attempts are excluded from Run counts, but a D cell with only a DNF is listed with a DNF note (precedent: gemini-4-neon a2 DNF). Run counts and dates come from `evals/2026-11-16/grid2-scores.csv` (official per-cell record) cross-checked against `evals/2026-11-16/run-ops.tsv` (per-run titles; noise-haiku and smoke runs excluded), `evals/2026-11-20/RESULTS.md` (`rg4-run-scores.tsv`, `CATCHUP-RESULTS.md`), `evals/2026-12-04/` campaign files, and the aggregate. Section D transcribes catalog rates from `docs/EVALS-AGGREGATE.md` and `evals/complete-grid-2026-12-04.prices.json`.

Where a campaign recorded one cost per grid row, that figure is transcribed on every effort cell of that row.

## A. Measured cells (one row per model × bench × effort)

| Model (catalog id used in runs) | Bench (code + version) | Effort | Runs | Measured | Campaign | Cost/task ($) | Tokens/run (k) | Notes |
|---|---|---|---|---|---|---|---|---|
| amazon-ergo-1.0 | D (D1) | high | n.t. | 2026-12-04 | evals/2026-12-04/ | n.t. | n.t. | D DNF (benchmark timeout mid-design); DNF cell listed but excluded from scoring (precedent: gemini-4-neon a2 DNF) |
| amazon-ergo-1.0 | DR2 (T4V2) | default | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.8 | n.t. |  |
| amazon-ergo-1.0 | I2 (IV2-RG4) | default | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.8 | n.t. |  |
| amazon-ergo-1.0 | IR (T3) | high | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.8 | n.t. | CSV:77 row-level label says default; depth log 003 + run dir say high |
| amazon-ergo-1.0 | O (T1) | default | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.8 | n.t. |  |
| claude-fable-5 | D (D1) | default | 1 | 2026-11-17 | evals/2026-11-16/ | ~$4 | 398.5 |  |
| claude-fable-5 | DR2 (T4V2) | default | 1 | 2026-11-17 | evals/2026-11-16/ | ~$4 | 306.5 |  |
| claude-fable-5 | I2 (IV2-RG3) | default | 1 | 2026-11-17 | evals/2026-11-16/ | ~$4 | 746.1 |  |
| claude-fable-5 | IR (T3) | default | 1 | 2026-11-17 | evals/2026-11-16/ | ~$4 | 127.6 |  |
| claude-fable-5 | O (T1) | default | 1 | 2026-11-17 | evals/2026-11-16/ | ~$4 | 130.3 | grid2 measured 2026-11-17; COMPARATORS.md:87-89 records 5.2 as screened in the 2026-11-20 catch-up campaign |
| claude-fable-5.2 | IR (T3) | default | 1 | 2026-11-20 | evals/2026-11-20/ | $0.497 | n.t. | screening only, n=1 cannot hold a routine role (2026-11-20) |
| claude-fable-5.2 | O (T1) | default | 1 | 2026-11-20 | evals/2026-11-20/ | $0.626 | n.t. |  |
| claude-haiku-5.5 | D (D1) | default | 4 | 2026-11-13, 2026-11-16 | evals/2026-11-16/ | $0.02-0.03 | 422.2 | first measured 2026-10-07 on the v1 benches |
| claude-haiku-5.5 | D (D1) | high | 2 | 2026-11-16 | evals/2026-11-16/ | $0.05 | 972.7 |  |
| claude-haiku-5.5 | D (D1) | low | 2 | 2026-11-16 | evals/2026-11-16/ | $0.02 | 407.0 |  |
| claude-haiku-5.5 | D (D1) | medium | 2 | 2026-11-16 | evals/2026-11-16/ | $0.02 | 609.1 | holds the low-cost design assignment (2026-11-16) |
| claude-haiku-5.5 | D (D1) | xhigh | 1 | 2026-11-16 | evals/2026-11-16/ | $0.03-0.42 | 1946.2 |  |
| claude-haiku-5.5 | DR2 (T4V2) | default | 2 | 2026-11-16 | evals/2026-11-16/ | $0.02-0.03 | 108.6 |  |
| claude-haiku-5.5 | DR2 (T4V2) | high | 2 | 2026-11-16 | evals/2026-11-16/ | $0.05 | 184.7 |  |
| claude-haiku-5.5 | DR2 (T4V2) | low | 2 | 2026-11-16 | evals/2026-11-16/ | $0.02 | 128.9 |  |
| claude-haiku-5.5 | DR2 (T4V2) | medium | 2 | 2026-11-16 | evals/2026-11-16/ | $0.02 | 109.6 |  |
| claude-haiku-5.5 | DR2 (T4V2) | xhigh | 2 | 2026-11-16 | evals/2026-11-16/ | $0.03-0.42 | 210.4 |  |
| claude-haiku-5.5 | I2 (IV2-RG3) | default | 4 | 2026-11-13, 2026-11-16 | evals/2026-11-16/ | $0.02-0.03 | 731.3 |  |
| claude-haiku-5.5 | I2 (IV2-RG3) | high | 2 | 2026-11-16 | evals/2026-11-16/ | $0.05 | 2629.2 |  |
| claude-haiku-5.5 | I2 (IV2-RG3) | low | 2 | 2026-11-16 | evals/2026-11-16/ | $0.02 | 523.7 |  |
| claude-haiku-5.5 | I2 (IV2-RG3) | medium | 2 | 2026-11-16 | evals/2026-11-16/ | $0.02 | 1176.7 |  |
| claude-haiku-5.5 | I2 (IV2-RG3) | xhigh | 1 | 2026-11-17 | evals/2026-11-16/ | $0.03-0.42 | 1680.1 |  |
| claude-haiku-5.5 | I2 (IV2-RG4) | default | 2 | 2026-11-19 | evals/2026-11-20/ | $0.02-0.03 | 757.3 | holds the low-cost implementation assignment; ceiling-censored (2026-11-20) |
| claude-haiku-5.5 | I2 (IV2-RG4) | high | 2 | 2026-11-19 | evals/2026-11-20/ | $0.05 | 2546.3 |  |
| claude-haiku-5.5 | IR (T3) | default | 2 | 2026-11-16 | evals/2026-11-16/ | $0.02-0.03 | 85.1 |  |
| claude-haiku-5.5 | IR (T3) | high | n.t. | n.t. | evals/2026-11-16/ | $0.05 | n.t. |  |
| claude-haiku-5.5 | IR (T3) | low | 1 | 2026-11-16 | evals/2026-11-16/ | $0.02 | 85.0 |  |
| claude-haiku-5.5 | IR (T3) | medium | n.t. | n.t. | evals/2026-11-16/ | $0.02 | n.t. |  |
| claude-haiku-5.5 | IR (T3) | xhigh | n.t. | n.t. | evals/2026-11-16/ | $0.03-0.42 | n.t. |  |
| claude-haiku-5.5 | O (T1) | default | 2 | 2026-11-17 | evals/2026-11-16/ | $0.02-0.03 | 177.9 |  |
| claude-haiku-5.5 | O (T1) | high | 1 | 2026-11-17 | evals/2026-11-16/ | $0.05 | 179.2 |  |
| claude-haiku-5.5 | O (T1) | low | 2 | 2026-11-17 | evals/2026-11-16/ | $0.02 | 128.0 |  |
| claude-haiku-5.5 | O (T1) | medium | 2 | 2026-11-17 | evals/2026-11-16/ | $0.02 | 177.9 |  |
| claude-haiku-5.5 | O (T1) | xhigh | 1 | 2026-11-17 | evals/2026-11-16/ | $0.03-0.42 | 244.0 |  |
| claude-opus-5.5 | D (D1) | default | 1 | 2026-11-13 | evals/2026-11-16/ | $0.95-1.82 | 870.3 |  |
| claude-opus-5.5 | DR2 (T4V2) | default | 1 | 2026-11-17 | evals/2026-11-16/ | $0.95-1.82 | 86.4 | 0/14, 2 FP - worst measured; the deep-configuration role must not review designs (2026-11-16) |
| claude-opus-5.5 | I2 (IV2-RG3) | default | 2 | 2026-11-13 | evals/2026-11-16/ | $0.95-1.82 | 909.5 |  |
| claude-opus-5.5 | I2 (IV2-RG4) | default | 2 | 2026-11-19 | evals/2026-11-20/ | $0.95-1.82 | 376.5 |  |
| claude-opus-5.5 | IR (T3) | default | 1 | 2026-11-17 | evals/2026-11-16/ | $0.95-1.82 | 127.7 |  |
| claude-opus-5.5 | O (T1) | default | 3 | 2026-11-17 | evals/2026-11-16/ | $0.95-1.82 | 130.6 | first measured 2026-09-29 (tier-1) |
| claude-sonnet-5.5 | D (D1) | high | 4 | 2026-11-13, 2026-11-16, 2026-11-18 | evals/2026-11-16/ | $0.40-1.26 | 1085.9 | holds the design-alternative assignment (2026-11-16) |
| claude-sonnet-5.5 | DR2 (T4V2) | high | 1 | 2026-11-17 | evals/2026-11-16/ | $0.40-1.26 | 221.8 |  |
| claude-sonnet-5.5 | DR2 (T4V3) | high | 2 | 2026-11-19 | evals/2026-11-20/ | $0.335 / $0.237 (per run) | 282.7 | unofficial, 1 family (2026-11-19) |
| claude-sonnet-5.5 | I2 (IV2-RG3) | high | 4 | 2026-11-13, 2026-11-18 | evals/2026-11-16/ | $0.40-1.26 | 457.5 |  |
| claude-sonnet-5.5 | I2 (IV2-RG4) | high | 2 | 2026-11-20 | evals/2026-11-20/ | $0.40-1.26 | 463.9 |  |
| claude-sonnet-5.5 | IR (T3) | high | n.t. | 2026-09-29, 2026-11-17 | evals/2026-11-16/ + docs/EVALS-AGGREGATE.md | $0.40-1.26 | 129.1 | best reviewer of its price class (2026-09-29) |
| claude-sonnet-5.5 | IR (T3) | medium | 4 | 2026-11-18 | evals/2026-11-16/ | $0.09-0.10 | 127.9 | holds the review assignment (2026-11-16) |
| claude-sonnet-5.5 | O (T1) | high | 3 | 2026-11-17 | evals/2026-11-16/ | $0.40-1.26 | 136.4 | first measured 2026-09-29 (best plan) |
| claude-sonnet-5.5 | O (T1) | medium | 2 | 2026-11-17 | evals/2026-11-16/ | $0.09-0.10 | 131.0 |  |
| deepseek-v4p1-flash | D (D1) | default | 1 | 2026-11-16 | evals/2026-11-16/ | $0.03 | 637.5 |  |
| deepseek-v4p1-flash | DR2 (T4V2) | default | 2 | 2026-11-16 | evals/2026-11-16/ | $0.03 | 138.6 |  |
| deepseek-v4p1-flash | I2 (IV2-RG3) | default | 1 | 2026-11-16 | evals/2026-11-16/ | $0.03 | 1438.4 |  |
| deepseek-v4p1-flash | I2 (IV2-RG4) | default | 2 | 2026-11-20 | evals/2026-11-20/ | $0.03 | 1481.5 |  |
| deepseek-v4p1-flash | IR (T3) | default | 2 | 2026-11-16 | evals/2026-11-16/ | $0.03 | 135.5 |  |
| deepseek-v4p1-flash | O (T1) | default | 2 | 2026-11-16 | evals/2026-11-16/ | $0.03 | 121.8 | provider build retired 2026-12-04 (replacement sweep) |
| deepseek-v4p1-flash-1017 | D (D1) | high | 2 | 2026-11-16 | evals/2026-11-16/ | $0.12 | 6914.7 | holds the high-effort design assignment (2026-11-16) |
| deepseek-v4p1-flash-1017 | D (D1) | low | 2 | 2026-11-16 | evals/2026-11-16/ | $0.07 | 779.9 |  |
| deepseek-v4p1-flash-1017 | D (D1) | max | 1 | 2026-11-25 | evals/2026-11-25/ | $0.05 | 10790.6 |  |
| deepseek-v4p1-flash-1017 | D (D1) | medium | 2 | 2026-11-16 | evals/2026-11-16/ | $0.10 | 1673.1 |  |
| deepseek-v4p1-flash-1017 | DR2 (T4V2) | high | 2 | 2026-11-16 | evals/2026-11-16/ | $0.12 | 180.1 |  |
| deepseek-v4p1-flash-1017 | DR2 (T4V2) | low | 2 | 2026-11-16 | evals/2026-11-16/ | $0.07 | 152.9 |  |
| deepseek-v4p1-flash-1017 | DR2 (T4V2) | max | 1 | 2026-11-25 | evals/2026-11-25/ | $0.05 | 99.0 |  |
| deepseek-v4p1-flash-1017 | DR2 (T4V2) | medium | 2 | 2026-11-16 | evals/2026-11-16/ | $0.10 | 93.4 |  |
| deepseek-v4p1-flash-1017 | I2 (IV2-RG3) | high | 2 | 2026-11-16 | evals/2026-11-16/ | $0.12 | 1448.1 |  |
| deepseek-v4p1-flash-1017 | I2 (IV2-RG3) | low | 2 | 2026-11-16 | evals/2026-11-16/ | $0.07 | 1091.2 |  |
| deepseek-v4p1-flash-1017 | I2 (IV2-RG4) | high | 2 | 2026-11-20 | evals/2026-11-20/ | $0.12 | 1680.6 |  |
| deepseek-v4p1-flash-1017 | I2 (IV2-RG4) | low | 2 | 2026-11-20 | evals/2026-11-20/ | $0.07 | 1309.0 |  |
| deepseek-v4p1-flash-1017 | I2 (IV2-RG4) | max | 1 | 2026-11-25 | evals/2026-11-25/ | $0.05 | 1612.5 |  |
| deepseek-v4p1-flash-1017 | I2 (IV2-RG4) | medium | 2 | 2026-11-20 | evals/2026-11-20/ | $0.10 | 1995.7 |  |
| deepseek-v4p1-flash-1017 | IR (T3) | high | 2 | 2026-11-16 | evals/2026-11-16/ | $0.12 | 173.1 | holds the review-alternative assignment (2026-11-16) |
| deepseek-v4p1-flash-1017 | IR (T3) | low | 2 | 2026-11-16 | evals/2026-11-16/ | $0.07 | 222.5 |  |
| deepseek-v4p1-flash-1017 | IR (T3) | max | 1 | 2026-11-25 | evals/2026-11-25/ | $0.05 | 320.3 |  |
| deepseek-v4p1-flash-1017 | IR (T3) | medium | 2 | 2026-11-16 | evals/2026-11-16/ | $0.10 | 224.1 |  |
| deepseek-v4p1-flash-1017 | O (T1) | high | 4 | 2026-11-16, 2026-11-17 | evals/2026-11-16/ | $0.12 | 184.3 |  |
| deepseek-v4p1-flash-1017 | O (T1) | low | 4 | 2026-11-16, 2026-11-17 | evals/2026-11-16/ | $0.07 | 139.8 |  |
| deepseek-v4p1-flash-1017 | O (T1) | max | 1 | 2026-11-25 | evals/2026-11-25/ | $0.05 | 129.5 |  |
| deepseek-v4p1-flash-1017 | O (T1) | medium | 4 | 2026-11-16, 2026-11-17 | evals/2026-11-16/ | $0.10 | 177.4 |  |
| ember-1 | D (D1) | high | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.26 | n.t. |  |
| ember-1 | D (D1) | max | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.31 | n.t. |  |
| ember-1 | DR2 (T4V2) | default | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.26 | n.t. | CSV:74 row-level label says high; campaign run dirs say default |
| ember-1 | IR (T3) | high | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.26 | n.t. | worst IR of the day (2026-12-04); first screened 2026-10-07 |
| ember-1 | IR (T3) | max | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.31 | n.t. |  |
| ember-1 | IR (T3) | n.t. | n.t. | 2026-10-07 | docs/EVALS-AGGREGATE.md | n.t. | n.t. | 3/3; no role at price |
| ember-1 | O (T1) | default | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.26 | n.t. | CSV:74 row-level label says high; campaign run dirs say default |
| ember-1 | O (T1) | n.t. | n.t. | 2026-10-07 | docs/EVALS-AGGREGATE.md | n.t. | n.t. | first screen; no role |
| fw-deepseek-v4-pro | IR (T3) | high | n.t. | 2026-09-30 | docs/EVALS-AGGREGATE.md | n.t. | n.t. | 2/3, family blind spot |
| fw-deepseek-v4-pro | O (T1) | high | n.t. | 2026-09-30 | docs/EVALS-AGGREGATE.md | n.t. | n.t. | tier-1 baseline caught; gateway id retired 2026-11-16 |
| gemini-3.8-flash | D (D1) | medium | 2 | 2026-11-17 | evals/2026-11-16/ | $0.04-0.09 | 602.8 |  |
| gemini-3.8-flash | DR2 (T4V2) | medium | 2 | 2026-11-17 | evals/2026-11-16/ | $0.04-0.09 | 539.8 |  |
| gemini-3.8-flash | I2 (IV2-RG3) | medium | 2 | 2026-11-17 | evals/2026-11-16/ | $0.04-0.09 | 3956.1 |  |
| gemini-3.8-flash | I2 (IV2-RG4) | medium | 2 | 2026-11-20 | evals/2026-11-20/ | $0.04-0.09 | 3970.7 |  |
| gemini-3.8-flash | IR (T3) | high | n.t. | n.t. | evals/2026-11-16/ | $0.05 | n.t. |  |
| gemini-3.8-flash | IR (T3) | low | n.t. | n.t. | evals/2026-11-16/ | $0.05 | n.t. | first measured 2026-09-29 (3/3) |
| gemini-3.8-flash | IR (T3) | medium | n.t. | n.t. | evals/2026-11-16/ | $0.04-0.09 | n.t. |  |
| gemini-3.8-flash | O (T1) | high | n.t. | n.t. | evals/2026-11-16/ | $0.05 | n.t. |  |
| gemini-3.8-flash | O (T1) | low | n.t. | n.t. | evals/2026-11-16/ | $0.05 | n.t. |  |
| gemini-3.8-flash | O (T1) | medium | n.t. | n.t. | evals/2026-11-16/ | $0.04-0.09 | n.t. |  |
| gemini-4-argon | D (D1) | high | 2 | 2026-11-16, 2026-11-17 | evals/2026-11-16/ | $0.13-0.96 | 242.2 |  |
| gemini-4-argon | DR2 (T4V2) | high | n.t. | n.t. | evals/2026-11-16/ | $0.13-0.96 | n.t. |  |
| gemini-4-argon | I2 (IV2-RG3) | high | 1 | 2026-11-16 | evals/2026-11-16/ | $0.13-0.96 | 534.1 |  |
| gemini-4-argon | I2 (IV2-RG4) | high | 3 | 2026-11-20 | evals/2026-11-20/ | $0.13-0.96 | 911.1 |  |
| gemini-4-argon | IR (T3) | high | 2 | 2026-11-17 | evals/2026-11-16/ | $0.13-0.96 | 119.6 |  |
| gemini-4-argon | IR (T3) | low | n.t. | n.t. | evals/2026-11-16/ | $0.09-0.12 | n.t. |  |
| gemini-4-argon | IR (T3) | medium | n.t. | n.t. | evals/2026-11-16/ | $0.08-0.09 | n.t. |  |
| gemini-4-argon | O (T1) | high | 1 | 2026-11-17 | evals/2026-11-16/ | $0.13-0.96 | 92.4 |  |
| gemini-4-argon | O (T1) | low | n.t. | n.t. | evals/2026-11-16/ | $0.09-0.12 | n.t. |  |
| gemini-4-argon | O (T1) | medium | n.t. | n.t. | evals/2026-11-16/ | $0.08-0.09 | n.t. |  |
| gemini-4-carbon | D (D1) | high | 1 | 2026-11-17 | evals/2026-11-16/ | $0.15-0.23 | 812.8 | first measured 2026-11-10 (best v2 10/14, no role at price) |
| gemini-4-carbon | DR2 (T4V2) | high | 1 | 2026-11-23 | evals/2026-11-23/ | $0.15-0.23 | n.t. |  |
| gemini-4-carbon | DR2 (T4V2) | low | n.t. | n.t. | evals/2026-11-16/ | $0.10-0.13 | n.t. |  |
| gemini-4-carbon | I2 (IV2-RG4) | high | 2 | 2026-11-20, 2026-11-23 | evals/2026-11-23/ | $0.15-0.23 | 1858.6 |  |
| gemini-4-carbon | IR (T3) | high | 1 | 2026-11-23 | evals/2026-11-23/ | $0.15-0.23 | n.t. |  |
| gemini-4-carbon | IR (T3) | low | n.t. | n.t. | evals/2026-11-16/ | $0.10-0.13 | n.t. |  |
| gemini-4-carbon | IR (T3) | medium | n.t. | n.t. | evals/2026-11-16/ | $0.15-0.21 | n.t. |  |
| gemini-4-carbon | O (T1) | high | 2 | 2026-11-17 | evals/2026-11-16/ | $0.15-0.23 | 101.7 |  |
| gemini-4-carbon | O (T1) | low | 2 | 2026-11-17 | evals/2026-11-16/ | $0.10-0.13 | 90.5 |  |
| gemini-4-carbon | O (T1) | medium | 2 | 2026-11-17 | evals/2026-11-16/ | $0.15-0.21 | 113.5 |  |
| gemini-4-hydrogen | D (D1) | high | 4 | 2026-11-13, 2026-11-16, 2026-12-04 | evals/2026-11-16/ + evals/2026-12-04/ | $0.08-0.65 / $0.31 | 528.5 | D high 6.75 (7.0/6.5, 2026-12-04; grid2-scores.csv:78; newmodels-depth log 008) |
| gemini-4-hydrogen | D (D1) | medium | 2 | 2026-11-13, 2026-11-17 | evals/2026-11-16/ | $0.09-0.29 | 221.4 |  |
| gemini-4-hydrogen | D (D1) | xhigh | 2 | 2026-11-17 | evals/2026-11-16/ | $0.50-0.90 | 1072.6 |  |
| gemini-4-hydrogen | DR2 (T4V2) | default | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.31 | n.t. | DR2 4.5/3 divergent (grid2-scores.csv:78; EVALS-AGGREGATE.md §2026-12-04); complete-grid DR2 arm (log 028) |
| gemini-4-hydrogen | DR2 (T4V2) | high | 4 | 2026-11-16 | evals/2026-11-16/ | $0.08-0.65 | 76.1 |  |
| gemini-4-hydrogen | DR2 (T4V2) | medium | 2 | 2026-11-16 | evals/2026-11-16/ | $0.09-0.29 | 59.7 |  |
| gemini-4-hydrogen | I2 (IV2-RG3) | high | 3 | 2026-11-13, 2026-11-17 | evals/2026-11-16/ | $0.08-0.65 | 867.2 |  |
| gemini-4-hydrogen | I2 (IV2-RG3) | medium | 2 | 2026-11-13, 2026-11-16 | evals/2026-11-16/ | $0.09-0.29 | 705.2 |  |
| gemini-4-hydrogen | I2 (IV2-RG3) | xhigh | 2 | 2026-11-17 | evals/2026-11-16/ | $0.50-0.90 | 516.4 |  |
| gemini-4-hydrogen | I2 (IV2-RG4) | default | 4 | 2026-11-20, 2026-12-04 | evals/2026-11-20/ + evals/2026-12-04/ | $0.08-0.65 / $0.31 | 870.1 | I2-RG4 13 unanimous, record-tying (2026-12-04; grid2-scores.csv:78; log 007); CSV:78 row-level label says high; depth log 007 + run dir say default (2026-11-20 RG4 arm remains high) |
| gemini-4-hydrogen | I2 (IV2-RG4) | medium | 2 | 2026-11-20 | evals/2026-11-20/ | $0.09-0.29 | 569.3 |  |
| gemini-4-hydrogen | IR (T3) | high | 4 | 2026-11-16, 2026-12-04 | evals/2026-11-16/ + evals/2026-12-04/ | $0.08-0.65 / $0.31 | 140.8 | IR 3.5 = median(1.0,3.5,3.5) 2/3+bonus (2026-12-04; grid2-scores.csv:78; depth log 009) |
| gemini-4-hydrogen | IR (T3) | medium | 2 | 2026-11-16 | evals/2026-11-16/ | $0.09-0.29 | 132.5 |  |
| gemini-4-hydrogen | O (T1) | default | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.31 | n.t. | O 6/6 (grid2-scores.csv:78; EVALS-AGGREGATE.md §2026-12-04); complete-grid O arm (log 027) |
| gemini-4-hydrogen | O (T1) | high | 2 | 2026-11-16, 2026-11-17 | evals/2026-11-16/ | $0.08-0.65 | 92.8 |  |
| gemini-4-hydrogen | O (T1) | medium | 1 | 2026-11-17 | evals/2026-11-16/ | $0.09-0.29 | 91.5 |  |
| gemini-4-neon | DR2 (T4V2) | default | 1 | 2026-11-20 | evals/2026-11-20/ | $0.116 (a1; DNF a2 $0.057 excluded) | n.t. | no role; a2 DNF (2026-11-20) |
| gemini-4-neon | IR (T3) | default | 2 | 2026-11-20 | evals/2026-11-20/ | $0.128 (0.131; 0.125) | n.t. |  |
| gemini-4-neon | O (T1) | default | 2 | 2026-11-20 | evals/2026-11-20/ | $0.158 (0.186; 0.130) | n.t. |  |
| glm-5p3 (non-flash) | IR (T3) | high | n.t. | 2026-10-14 | docs/EVALS-AGGREGATE.md | n.t. | n.t. | claimed-only T2; no role |
| glm-5p3 (non-flash) | IR (T3) | low | n.t. | 2026-10-14 | docs/EVALS-AGGREGATE.md | n.t. | n.t. | 2/3+3; dominated |
| glm-5p3 (non-flash) | O (T1) | high | n.t. | 2026-10-14 | docs/EVALS-AGGREGATE.md | n.t. | n.t. | PASS; no role bought |
| glm-5p3 (non-flash) | O (T1) | low | n.t. | 2026-10-14 | docs/EVALS-AGGREGATE.md | n.t. | n.t. | ~10x flash cost; dominated |
| glm-5p3-flash | D (D1) | high | 3 | 2026-11-13, 2026-11-16 | evals/2026-11-16/ | $0.03 | 387.4 |  |
| glm-5p3-flash | D (D1) | low | 2 | 2026-11-13 | evals/2026-11-16/ | $0.01 | 216.9 |  |
| glm-5p3-flash | DR2 (T4V2) | high | 2 | 2026-11-16 | evals/2026-11-16/ | $0.03 | 192.7 |  |
| glm-5p3-flash | DR2 (T4V2) | low | 2 | 2026-11-16 | evals/2026-11-16/ | $0.01 | 56.8 |  |
| glm-5p3-flash | I2 (IV2-RG3) | high | 2 | 2026-11-13 | evals/2026-11-16/ | $0.03 | 896.3 |  |
| glm-5p3-flash | I2 (IV2-RG3) | low | 2 | 2026-11-16 | evals/2026-11-16/ | $0.01 | 712.8 |  |
| glm-5p3-flash | I2 (IV2-RG4) | high | 2 | 2026-11-20 | evals/2026-11-20/ | $0.03 | 766.6 |  |
| glm-5p3-flash | I2 (IV2-RG4) | low | 2 | 2026-11-20 | evals/2026-11-20/ | $0.01 | 818.2 |  |
| glm-5p3-flash | IR (T3) | high | 4 | 2026-11-18 | evals/2026-11-16/ | $0.03 | 129.5 |  |
| glm-5p3-flash | IR (T3) | low | 2 | 2026-11-16 | evals/2026-11-16/ | $0.01 | 84.8 |  |
| glm-5p3-flash | O (T1) | high | 2 | 2026-11-17 | evals/2026-11-16/ | $0.03 | 146.3 |  |
| glm-5p3-flash | O (T1) | low | 2 | 2026-11-18 | evals/2026-11-16/ | $0.01 | 113.7 |  |
| glm-5p3-flash | O (T1) | max | 3 | 2026-11-23 | evals/2026-11-23/ | $0.0056-0.0073 | 127.2 | holds orchestration arm on price (2026-11-23) |
| gpt-5.6-terra | IR (T3) | n.t. | n.t. | 2026-09-29 | docs/EVALS-AGGREGATE.md | n.t. | n.t. | dominated by sol |
| gpt-5.6-terra | O (T1) | n.t. | n.t. | 2026-09-29 | docs/EVALS-AGGREGATE.md | n.t. | n.t. | dominated by sol |
| gpt-6-astra | D (D1) | default | 1 | 2026-11-17 | evals/2026-11-16/ | ~$4 | 549.6 | conflict: grid2 measured 2026-11-17 although aggregate lists price-rejected without a run |
| gpt-6-astra | DR2 (T4V2) | default | 1 | 2026-11-17 | evals/2026-11-16/ | ~$4 | 144.0 |  |
| gpt-6-astra | I2 (IV2-RG3) | default | 1 | 2026-11-17 | evals/2026-11-16/ | ~$4 | 572.5 |  |
| gpt-6-astra | IR (T3) | default | 1 | 2026-11-17 | evals/2026-11-16/ | ~$4 | 403.8 |  |
| gpt-6-astra | O (T1) | default | 1 | 2026-11-17 | evals/2026-11-16/ | ~$4 | 120.5 |  |
| gpt-6-luna | IR (T3) | n.t. | n.t. | 2026-09-30 | docs/EVALS-AGGREGATE.md | n.t. | n.t. | 2/3; nothing beats glm-flash/deepseek (gw) |
| gpt-6-luna | O (T1) | n.t. | n.t. | 2026-09-30 | docs/EVALS-AGGREGATE.md | n.t. | n.t. | cheap, clean, shallow plans (gw) |
| gpt-6-sol | IR (T3) | n.t. | n.t. | 2026-09-29 | docs/EVALS-AGGREGATE.md | n.t. | n.t. | replaced by 6.1-sol |
| gpt-6-sol | O (T1) | n.t. | n.t. | 2026-09-29 | docs/EVALS-AGGREGATE.md | n.t. | n.t. | replaced by 6.1-sol at same price |
| gpt-6.1-sol | D (D1) | medium | 2 | 2026-11-17 | evals/2026-11-16/ | $0.09-0.10 | 360.1 |  |
| gpt-6.1-sol | DR2 (T4V2) | medium | 2 | 2026-11-17 | evals/2026-11-16/ | $0.09-0.10 | 70.2 | out of contention 2026-10-26; bench-v2 recheck 2/14 (2026-11-12) |
| gpt-6.1-sol | I2 (IV2-RG3) | medium | 2 | 2026-11-17 | evals/2026-11-16/ | $0.09-0.10 | 518.8 |  |
| gpt-6.1-sol | IR (T3) | default | n.t. | 2026-09-29 | docs/EVALS-AGGREGATE.md | n.t. | n.t. | 2/3+1 bonus, 0 FP |
| gpt-6.1-sol | IR (T3) | low | n.t. | n.t. | evals/2026-11-16/ | $0.09 | n.t. | first measured 2026-09-29 (2/3+1 bonus, 0 FP) |
| gpt-6.1-sol | IR (T3) | medium | n.t. | n.t. | evals/2026-11-16/ | $0.09-0.10 | n.t. |  |
| gpt-6.1-sol | IR (T3) | xhigh | n.t. | n.t. | evals/2026-11-16/ | $0.09 | n.t. |  |
| gpt-6.1-sol | O (T1) | default | n.t. | 2026-09-29 | docs/EVALS-AGGREGATE.md | n.t. | n.t. | tier-1 plan |
| gpt-6.1-sol | O (T1) | low | n.t. | n.t. | evals/2026-11-16/ | $0.09 | n.t. |  |
| gpt-6.1-sol | O (T1) | medium | n.t. | n.t. | evals/2026-11-16/ | $0.09-0.10 | n.t. |  |
| gpt-6.1-sol | O (T1) | xhigh | n.t. | n.t. | evals/2026-11-16/ | $0.09 | n.t. |  |
| gpt-6.1-terra | D (D1) | high | 2 | 2026-11-17, 2026-12-04 | evals/2026-11-16/ + evals/2026-12-04/ | $0.05 / $0.08 | 410.8 (1/2 runs) | 2026-12-04 D high 5.25 (D-terra-high-a1, D 6.0/4.5) added; campaign note in grid2-scores.csv:82 |
| gpt-6.1-terra | D (D1) | low | 1 | 2026-11-17 | evals/2026-11-16/ | $0.05 | 181.1 |  |
| gpt-6.1-terra | D (D1) | medium | 2 | 2026-11-13 | evals/2026-11-16/ | $0.04-0.14 | 378.7 |  |
| gpt-6.1-terra | D (D1) | xhigh | 1 | 2026-11-17 | evals/2026-11-16/ | $0.05 | 179.1 |  |
| gpt-6.1-terra | DR2 (T4V2) | default | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.08 | n.t. |  |
| gpt-6.1-terra | DR2 (T4V2) | high | 1 | 2026-11-17 | evals/2026-11-16/ | $0.05 | 70.1 |  |
| gpt-6.1-terra | DR2 (T4V2) | low | 1 | 2026-11-17 | evals/2026-11-16/ | $0.05 | 97.9 |  |
| gpt-6.1-terra | DR2 (T4V2) | medium | n.t. | n.t. | evals/2026-11-16/ | $0.04-0.14 | n.t. |  |
| gpt-6.1-terra | DR2 (T4V2) | xhigh | 1 | 2026-11-17 | evals/2026-11-16/ | $0.05 | 47.3 |  |
| gpt-6.1-terra | I2 (IV2-RG3) | high | 1 | 2026-11-17 | evals/2026-11-16/ | $0.05 | 475.7 |  |
| gpt-6.1-terra | I2 (IV2-RG3) | low | 1 | 2026-11-17 | evals/2026-11-16/ | $0.05 | 488.4 |  |
| gpt-6.1-terra | I2 (IV2-RG3) | medium | 2 | 2026-11-13 | evals/2026-11-16/ | $0.04-0.14 | 454.6 |  |
| gpt-6.1-terra | I2 (IV2-RG3) | xhigh | 1 | 2026-11-17 | evals/2026-11-16/ | $0.05 | 532.0 |  |
| gpt-6.1-terra | I2 (IV2-RG4) | default | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.08 | n.t. |  |
| gpt-6.1-terra | I2 (IV2-RG4) | medium | 2 | 2026-11-20 | evals/2026-11-20/ | $0.04-0.14 | 488.6 |  |
| gpt-6.1-terra | IR (T3) | high | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.08 | n.t. | CSV:81 row-level label says default; depth log 015 + run dir say high |
| gpt-6.1-terra | IR (T3) | high | n.t. | n.t. | evals/2026-11-16/ | $0.05 | n.t. |  |
| gpt-6.1-terra | IR (T3) | low | n.t. | n.t. | evals/2026-11-16/ | $0.05 | n.t. |  |
| gpt-6.1-terra | IR (T3) | medium | n.t. | n.t. | evals/2026-11-16/ | $0.04-0.14 | n.t. |  |
| gpt-6.1-terra | IR (T3) | xhigh | n.t. | n.t. | evals/2026-11-16/ | $0.05 | n.t. |  |
| gpt-6.1-terra | O (T1) | default | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.08 | n.t. | O8=7 (grid2-scores.csv:81); complete-grid-retry O arm |
| gpt-6.1-terra | O (T1) | high | 2 | 2026-11-17 | evals/2026-11-16/ | $0.05 | 101.1 |  |
| gpt-6.1-terra | O (T1) | low | 2 | 2026-11-17 | evals/2026-11-16/ | $0.05 | 98.3 |  |
| gpt-6.1-terra | O (T1) | medium | 2 | 2026-11-17 | evals/2026-11-16/ | $0.04-0.14 | 111.7 | first measured 2026-10-26 (v1 grid, quality parity with sol at half price) |
| gpt-6.1-terra | O (T1) | xhigh | 2 | 2026-11-17 | evals/2026-11-16/ | $0.05 | 98.6 |  |
| gpt-6.2-astra | D (D1) | default | 1 | 2026-11-20 | evals/2026-11-20/ | $0.501 | n.t. |  |
| gpt-6.2-astra | DR2 (T4V2) | default | 1 | 2026-11-20 | evals/2026-11-20/ | $0.382 | n.t. |  |
| gpt-6.2-astra | I2 (IV2-RG4) | default | 1 | 2026-11-20 | evals/2026-11-20/ | $0.313 | n.t. | no role; deep-class re-entry not reopened (2026-11-20, n=1) |
| gpt-6.2-astra | IR (T3) | default | 1 | 2026-11-20 | evals/2026-11-20/ | $0.318 | n.t. |  |
| gpt-6.2-astra | O (T1) | default | 1 | 2026-11-20 | evals/2026-11-20/ | $0.307 | n.t. |  |
| gpt-6.2-sol | D (D1) | high | 2 | 2026-11-18 | evals/2026-11-16/ | $0.10-0.60 | 218.6 |  |
| gpt-6.2-sol | DR2 (T4V2) | high | 2 | 2026-11-18 | evals/2026-11-16/ | $0.10-0.60 | 213.4 |  |
| gpt-6.2-sol | I2 (IV2-RG3) | high | 2 | 2026-11-18 | evals/2026-11-16/ | $0.10-0.60 | 560.9 | takes no role; the high-effort implementation cell needs I2 >= 9 (2026-11-16, 2026-11-17) |
| gpt-6.2-sol | IR (T3) | high | 2 | 2026-11-18 | evals/2026-11-16/ | $0.10-0.60 | 149.4 |  |
| gpt-6.2-sol | O (T1) | high | 2 | 2026-11-18 | evals/2026-11-16/ | $0.10-0.60 | 110.8 |  |
| grok-4-20-reasoning | IR (T3) | n.t. | n.t. | 2026-09-30 | docs/EVALS-AGGREGATE.md | n.t. | n.t. | wrong T3 mechanism (gw) |
| grok-4-20-reasoning | O (T1) | n.t. | n.t. | 2026-09-30 | docs/EVALS-AGGREGATE.md | n.t. | n.t. | hallucinated repo structure (gw) |
| grok-4.7 | D (D1) | default | 1 | 2026-11-23 | evals/2026-11-23/ | $0.15-0.33 | 255.7 |  |
| grok-4.7 | D (D1) | high | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.08 | n.t. | D high 7.25 (newmodels-depth D a1, 2026-12-04); provider outage killed first O/DR2 attempts |
| grok-4.7 | DR2 (T4V2) | default | 4 | 2026-11-20, 2026-11-23, 2026-12-05 | evals/catchup-grok-2026-11-20.json + evals/grok-confirm-2026-11-23.json + evals/retry-nemotron-grok-2026-12-05.json | $0.15-0.33 / $0.21 | 152.7 (3/4 runs) | alternative2 slot withdrawn (2026-11-23); 4 valid runs (2 × 2026-11-20 + 1 × 2026-11-23 + 1 × 2026-12-05); two 2026-12-04 attempts DNF (provider outage, no report) |
| grok-4.7 | I2 (IV2-RG4) | default | 1 | 2026-11-23 | evals/grok-confirm-2026-11-23.json | $0.15-0.33 | 418.0 |  |
| grok-4.7 | IR (T3) | default | 3 traced; rest n.t. | 2026-11-20, 2026-11-23, 2026-12-05 | evals/catchup-grok-2026-11-20.json + evals/grok-confirm-2026-11-23.json + evals/retry-nemotron-grok-2026-12-05.json | $0.15-0.33 / $0.21 | 135.6 | re-measured 2026-12-05 (4.75); 2026-11-20 and 2026-11-23 cells also on record; 3 traced default runs (2 × 2026-11-20 + 1 × 2026-11-23); 2026-12-05 is a panel re-fold, no new run traced |
| grok-4.7 | IR (T3) | high | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.08 | n.t. | IR 3/3 at high too (CSV:80; depth log 012, dir IR-grok-4.7-high-a1); provider outage killed first O/DR2 attempts |
| grok-4.7 | O (T1) | default | 2 | 2026-11-23, 2026-12-05 | evals/grok-confirm-2026-11-23.json + evals/retry-nemotron-grok-2026-12-05.json | $0.15-0.33 / $0.21 | 152.8 (1/2 runs) | 2 valid runs (1 × 2026-11-23 + 1 × 2026-12-05); two 2026-12-04 attempts DNF (provider outage) |
| hy4-flash | D (D1) | default | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.017 | n.t. |  |
| hy4-flash | D (D1) | high | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.015 | n.t. |  |
| hy4-flash | DR2 (T4V2) | default | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.017 | n.t. |  |
| hy4-flash | I2 (IV2-RG4) | default | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.017 | n.t. |  |
| hy4-flash | IR (T3) | default | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.017 | n.t. |  |
| hy4-flash | IR (T3) | high | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.015 | n.t. |  |
| hy4-flash | O (T1) | default | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.017 | n.t. |  |
| inkling-2-mini | DR2 (T4V2) | default | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.052 | n.t. |  |
| inkling-2-mini | I2 (IV2-RG4) | default | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.052 | n.t. |  |
| inkling-2-mini | IR (T3) | default | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.052 | n.t. |  |
| inkling-2-mini | O (T1) | default | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.052 | n.t. |  |
| inkling-2-mini | O (T1) | low | 2 | 2026-12-09 | evals/2026-12-09/ | $0.0073 | 37.1-38.5 | O 5.38/8 (panel glm+sonnet, spread ≤0.5) — below default 7.5; effort sweep confirms default stays the best O effort |
| inkling-2-mini | O (T1) | high | 2 | 2026-12-09 | evals/2026-12-09/ | $0.0094 | 40.0-40.1 | O 6.88/8 (panel glm+sonnet, spread ≤0.5) — below default 7.5; high-a1 assumed green baseline |
| inkling-2-small | D (D1) | high | n.t. | 2026-12-04 | evals/2026-12-04/ | n.t. | n.t. |  |
| inkling-2-small | D (D1) | max | n.t. | 2026-12-04 | evals/2026-12-04/ | n.t. | n.t. |  |
| inkling-2-small | DR2 (T4V2) | default | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.082 | n.t. |  |
| inkling-2-small | I2 (IV2-RG4) | default | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.082 | n.t. | bench record 13, gate-1 saturated (2026-12-04) |
| inkling-2-small | IR (T3) | default | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.082 | n.t. |  |
| inkling-2-small | O (T1) | default | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.082 | n.t. |  |
| kimi-k3 | D (D1) | high | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.39 | n.t. |  |
| kimi-k3 | D (D1) | max | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.87 | n.t. |  |
| kimi-k3 | DR2 (T4V2) | default | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.39 | n.t. | CSV:72 row-level label says high; campaign run dirs say default |
| kimi-k3 | IR (T3) | high | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.39 | n.t. |  |
| kimi-k3 | IR (T3) | max | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.87 | n.t. |  |
| kimi-k3 | O (T1) | default | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.39 | n.t. | CSV:72 row-level label says high; campaign run dirs say default |
| kimi-k3p1-pro | D (D1) | high | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.62 | n.t. |  |
| kimi-k3p1-pro | D (D1) | max | n.t. | 2026-12-04 | evals/2026-12-04/ | $1.15 | n.t. |  |
| kimi-k3p1-pro | D (D1) | medium | n.t. | 2026-11-17 | evals/2026-11-16/ | $0.15-0.20 | n.t. |  |
| kimi-k3p1-pro | DR2 (T4V2) | default | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.62 | n.t. | CSV:70 row-level label says high; campaign run dirs say default |
| kimi-k3p1-pro | DR2 (T4V2) | medium | n.t. | 2026-11-17 | evals/2026-11-16/ | $0.15-0.20 | n.t. |  |
| kimi-k3p1-pro | I2 (IV2-RG3) | medium | n.t. | 2026-11-17 | evals/2026-11-16/ | $0.15-0.20 | n.t. |  |
| kimi-k3p1-pro | I2 (IV2-RG4) | medium | n.t. | 2026-11-20 | evals/2026-11-20/ | $0.15-0.20 | n.t. |  |
| kimi-k3p1-pro | IR (T3) | high | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.62 | n.t. |  |
| kimi-k3p1-pro | IR (T3) | max | n.t. | 2026-12-04 | evals/2026-12-04/ | $1.15 | n.t. |  |
| kimi-k3p1-pro | IR (T3) | medium | n.t. | 2026-11-17 | evals/2026-11-16/ | $0.15-0.20 | n.t. |  |
| kimi-k3p1-pro | O (T1) | high | 2 | 2026-11-17 | evals/2026-11-16/ | $0.16-0.19 | n.t. |  |
| kimi-k3p1-pro | O (T1) | medium | n.t. | 2026-11-17 | evals/2026-11-16/ | $0.15-0.20 | n.t. | grid2 short name "kimi" = kimi-k3p1-pro (cost ledger) |
| mai-code-2 | D (D1) | default | 1 | 2026-11-22 | evals/2026-11-22/ | $0.008-0.064 | 270.1 |  |
| mai-code-2 | D (D1) | high | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.03 | n.t. |  |
| mai-code-2 | DR2 (T4V2) | default | 2 | 2026-11-22, 2026-12-04 | evals/2026-11-22/ + evals/2026-12-04/ | $0.008-0.064 / $0.03 | 73.2 (1/2 runs) | CSV:83 row-level label says high; campaign run dir says default |
| mai-code-2 | I2 (IV2-RG4) | default | 2 | 2026-11-22, 2026-12-04 | evals/2026-11-22/ + evals/2026-12-04/ | $0.008-0.064 / $0.03 | 1018.8 (1/2 runs) | CSV:83 row-level label says high; campaign run dir says default |
| mai-code-2 | IR (T3) | default | 1 | 2026-11-22 | evals/2026-11-22/ | $0.008-0.064 | 77.7 |  |
| mai-code-2 | IR (T3) | high | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.03 | n.t. |  |
| mai-code-2 | O (T1) | default | 1 | 2026-11-22 | evals/2026-11-22/ | $0.008-0.064 | 48.9 |  |
| mai-code-2-flash | D (D1) | default | 1 | 2026-11-22 | evals/2026-11-22/ | $0.0006 (per run, DNF) | 47.8 | D DNF — no DESIGN-d1.md, model refused citing a docs-connector blocker (grid2-scores.csv:52); DNF cell listed but excluded from scoring (precedent: gemini-4-neon a2 DNF) |
| mai-code-2-flash | DR2 (T4V2) | default | 2 | 2026-11-22, 2026-12-04 | evals/2026-11-22/ + evals/2026-12-04/ | $0.001-0.022 / $0.006 | 73.9 (1/2 runs) | DR2 6.5 (2026-11-22) / 6 (2026-12-04 bulk); grid2-scores.csv:52, :84 |
| mai-code-2-flash | I2 (IV2-RG4) | default | 2 | 2026-11-22, 2026-12-04 | evals/2026-11-22/ + evals/2026-12-04/ | $0.001-0.022 / $0.006 | 1046.0 (1/2 runs) | I2-RG4 9 (2026-11-22) / 10 (2026-12-04 bulk-retry); grid2-scores.csv:52, :84 |
| mai-code-2-flash | IR (T3) | default | 2 | 2026-11-22, 2026-12-04 | evals/2026-11-22/ + evals/2026-12-04/ | $0.001-0.022 / $0.006 | 439.5 (1/2 runs) | IR 2 (2026-11-22) / 2.0 (2026-12-04 bulk-retry); grid2-scores.csv:52, :84 |
| mai-code-2-flash | O (T1) | default | 2 | 2026-11-22, 2026-12-04 | evals/2026-11-22/ + evals/2026-12-04/ | $0.001-0.022 / $0.006 | 48.9 (1/2 runs) | O 5 (2026-11-22) / 6 (2026-12-04 bulk); grid2-scores.csv:52, :84 |
| minimax-m3 | D (D1) | high | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.05 | n.t. |  |
| minimax-m3 | D (D1) | max | n.t. | 2026-12-04 | evals/2026-12-04/ | n.t. | n.t. | D max DNF (CSV:76 "max arm DNF"; run dir D-minimax-m3-max-a1, newmodels-strong log 018 timed out before design); DNF cell listed but excluded from scoring (precedent: gemini-4-neon a2 DNF) |
| minimax-m3 | DR2 (T4V2) | default | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.05 | n.t. | crushed by flash sibling (2026-12-04); CSV:76 row-level label says high; campaign run dirs say default |
| minimax-m3 | IR (T3) | high | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.05 | n.t. |  |
| minimax-m3 | O (T1) | default | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.05 | n.t. | CSV:76 row-level label says high; campaign run dirs say default |
| minimax-m3p1-flash | D (D1) | high | 1 | 2026-11-17 | evals/2026-11-16/ | $0.05 | 1437.5 |  |
| minimax-m3p1-flash | D (D1) | low | 2 | 2026-11-16 | evals/2026-11-16/ | $0.03 | 860.1 |  |
| minimax-m3p1-flash | D (D1) | max | 1 | 2026-11-25 | evals/2026-11-25/ | $0.149 | 4345.1 | CSV:56 note "D arm $0.149" — arm-level figure wins |
| minimax-m3p1-flash | D (D1) | medium | 2 | 2026-11-13, 2026-11-16 | evals/2026-11-16/ | $0.04 | 945.0 | first measured 2026-10-23 (low-cost design-review cell) |
| minimax-m3p1-flash | D (D1) | xhigh | 2 | 2026-11-17 | evals/2026-11-16/ | $0.03 | 6384.7 |  |
| minimax-m3p1-flash | DR2 (T4V2) | high | 2 | 2026-11-16 | evals/2026-11-16/ | $0.05 | 179.3 |  |
| minimax-m3p1-flash | DR2 (T4V2) | low | 2 | 2026-11-16 | evals/2026-11-16/ | $0.03 | 120.1 |  |
| minimax-m3p1-flash | DR2 (T4V2) | max | 1 | 2026-11-25 | evals/2026-11-25/ | $0.047 | 536.1 |  |
| minimax-m3p1-flash | DR2 (T4V2) | medium | 2 | 2026-11-16 | evals/2026-11-16/ | $0.04 | 137.0 |  |
| minimax-m3p1-flash | DR2 (T4V2) | xhigh | 2 | 2026-11-16 | evals/2026-11-16/ | $0.03 | 213.8 | holds the design-review assignment (2026-11-16) |
| minimax-m3p1-flash | DR2 (T4V3) | xhigh | 2 | 2026-11-19 | evals/2026-11-20/ | $0.043 / $0.038 (per run) | 888.1 | official 13.5 on v3 = 2 runs (r43=13, r43b=14) / 4 panel scores; never compared with T4V2 (2026-11-19) |
| minimax-m3p1-flash | I2 (IV2-RG3) | high | 2 | 2026-11-16 | evals/2026-11-16/ | $0.05 | 2847.5 |  |
| minimax-m3p1-flash | I2 (IV2-RG3) | low | 2 | 2026-11-16 | evals/2026-11-16/ | $0.03 | 2729.8 |  |
| minimax-m3p1-flash | I2 (IV2-RG3) | medium | 2 | 2026-11-13, 2026-11-16 | evals/2026-11-16/ | $0.04 | 2607.2 |  |
| minimax-m3p1-flash | I2 (IV2-RG3) | xhigh | 3 | 2026-11-17, 2026-11-18 | evals/2026-11-16/ | $0.03 | 2463.5 |  |
| minimax-m3p1-flash | I2 (IV2-RG4) | low | 2 | 2026-11-20 | evals/2026-11-20/ | $0.03 | 2997.6 |  |
| minimax-m3p1-flash | I2 (IV2-RG4) | max | 1 | 2026-11-25 | evals/2026-11-25/ | $0.047 | 231.1 |  |
| minimax-m3p1-flash | I2 (IV2-RG4) | medium | 2 | 2026-11-20 | evals/2026-11-20/ | $0.04 | 1939.4 |  |
| minimax-m3p1-flash | I2 (IV2-RG4) | xhigh | 2 | 2026-11-19 | evals/2026-11-20/ | $0.03 | 2129.0 | holds the high-effort implementation assignment; gate-1 saturated (2026-11-20) |
| minimax-m3p1-flash | IR (T3) | high | 2 | 2026-11-16 | evals/2026-11-16/ | $0.05 | 246.9 |  |
| minimax-m3p1-flash | IR (T3) | low | 2 | 2026-11-16 | evals/2026-11-16/ | $0.03 | 132.7 |  |
| minimax-m3p1-flash | IR (T3) | max | 1 | 2026-11-25 | evals/2026-11-25/ | $0.047 | 274.0 |  |
| minimax-m3p1-flash | IR (T3) | medium | 2 | 2026-11-16 | evals/2026-11-16/ | $0.04 | 256.1 |  |
| minimax-m3p1-flash | IR (T3) | xhigh | 2 | 2026-11-16 | evals/2026-11-16/ | $0.03 | 278.3 | holds the low-cost review assignment (2026-11-16) |
| minimax-m3p1-flash | O (T1) | high | 4 | 2026-11-16, 2026-11-17 | evals/2026-11-16/ | $0.05 | 181.7 |  |
| minimax-m3p1-flash | O (T1) | low | 4 | 2026-11-16, 2026-11-17 | evals/2026-11-16/ | $0.03 | 104.7 |  |
| minimax-m3p1-flash | O (T1) | max | 1 | 2026-11-25 | evals/2026-11-25/ | $0.047 | 245.3 |  |
| minimax-m3p1-flash | O (T1) | medium | 4 | 2026-11-16, 2026-11-17 | evals/2026-11-16/ | $0.04 | 151.1 |  |
| minimax-m3p1-flash | O (T1) | xhigh | 4 | 2026-11-16, 2026-11-17 | evals/2026-11-16/ | $0.03 | 205.0 |  |
| muse-spark | IR (T3) | high | n.t. | 2026-10-16 | docs/EVALS-AGGREGATE.md | $0.1199 | n.t. | 3/3, 0 FP |
| muse-spark | IR (T3) | low | n.t. | 2026-10-16 | docs/EVALS-AGGREGATE.md | $0.1060 | n.t. | 3/3, 0 FP; no role |
| muse-spark | IR (T3) | medium | n.t. | 2026-10-16 | docs/EVALS-AGGREGATE.md | $0.1240 | n.t. | 3/3, 0 FP |
| muse-spark | IR (T3) | xhigh | n.t. | 2026-10-16 | docs/EVALS-AGGREGATE.md | $0.0900 | n.t. | 3/3, 0 FP |
| muse-spark | O (T1) | high | n.t. | 2026-10-16 | docs/EVALS-AGGREGATE.md | $0.1739 | n.t. | no role |
| muse-spark | O (T1) | low | n.t. | 2026-10-16 | docs/EVALS-AGGREGATE.md | $0.0887 | n.t. | no role; distinct id from muse-spark-open |
| muse-spark | O (T1) | medium | n.t. | 2026-10-16 | docs/EVALS-AGGREGATE.md | $0.0662 | n.t. | no role |
| muse-spark | O (T1) | xhigh | n.t. | 2026-10-16 | docs/EVALS-AGGREGATE.md | $0.1038 | n.t. | invents a green baseline |
| muse-spark-open | D (D1) | high | n.t. | 2026-12-04 | evals/2026-12-04/ | n.t. | n.t. |  |
| muse-spark-open | D (D1) | max | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.25 | n.t. |  |
| muse-spark-open | D (D1) | medium | 2 | 2026-11-17 | evals/2026-11-16/ | $0.07-0.12 | 325.4 |  |
| muse-spark-open | DR2 (T4V2) | default | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.07 | n.t. | best design-review measured, 10/10 (2026-12-04; CSV:68 "$0.07 DR2 arm"); CSV:68 row-level label says max; campaign run dirs say default |
| muse-spark-open | DR2 (T4V2) | medium | 2 | 2026-11-17 | evals/2026-11-16/ | $0.07-0.12 | 220.8 |  |
| muse-spark-open | I2 (IV2-RG3) | medium | 2 | 2026-11-17 | evals/2026-11-16/ | $0.07-0.12 | 1099.1 |  |
| muse-spark-open | I2 (IV2-RG4) | medium | 2 | 2026-11-20 | evals/2026-11-20/ | $0.07-0.12 | 1173.8 |  |
| muse-spark-open | IR (T3) | high | n.t. | 2026-12-04 | evals/2026-12-04/ | n.t. | n.t. |  |
| muse-spark-open | IR (T3) | low | n.t. | n.t. | evals/2026-11-16/ | $0.09-0.11 | n.t. |  |
| muse-spark-open | IR (T3) | max | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.25 | n.t. |  |
| muse-spark-open | IR (T3) | medium | 4 | 2026-11-17, 2026-11-18 | evals/2026-11-16/ | $0.07-0.12 | 121.2 |  |
| muse-spark-open | IR (T3) | xhigh | n.t. | n.t. | evals/2026-11-16/ | $0.09-0.10 | n.t. |  |
| muse-spark-open | O (T1) | high | n.t. | n.t. | evals/2026-11-16/ | $0.12-0.17 | n.t. |  |
| muse-spark-open | O (T1) | low | n.t. | n.t. | evals/2026-11-16/ | $0.09-0.11 | n.t. |  |
| muse-spark-open | O (T1) | default | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.25 | n.t. | CSV:68 row-level label says max; campaign run dirs say default |
| muse-spark-open | O (T1) | medium | 2 | 2026-11-17 | evals/2026-11-16/ | $0.07-0.12 | 152.2 |  |
| muse-spark-open | O (T1) | xhigh | n.t. | n.t. | evals/2026-11-16/ | $0.09-0.10 | n.t. |  |
| nemotron-lightning-3p5-30b-a3b | O (T1) | n.t. | n.t. | 2026-09-30 | docs/EVALS-AGGREGATE.md | n.t. | n.t. | 5/12 degenerate loops; unreliable (nemotron) |
| qwen3p8-2p4t-a95b | D (D1) | medium | 2 | 2026-11-17 | evals/2026-11-16/ | $0.30-0.68 | 551.3 |  |
| qwen3p8-2p4t-a95b | D (D1) | xhigh | 4 | 2026-11-16 | evals/2026-11-16/ | $0.95-1.19 | 1568.5 |  |
| qwen3p8-2p4t-a95b | DR2 (T4V2) | medium | 2 | 2026-11-17 | evals/2026-11-16/ | $0.30-0.68 | 304.3 |  |
| qwen3p8-2p4t-a95b | DR2 (T4V2) | xhigh | n.t. | n.t. | evals/2026-11-16/ | $0.95-1.19 | n.t. |  |
| qwen3p8-2p4t-a95b | I2 (IV2-RG3) | medium | 2 | 2026-11-17 | evals/2026-11-16/ | $0.30-0.68 | 1288.1 |  |
| qwen3p8-2p4t-a95b | I2 (IV2-RG3) | xhigh | 2 | 2026-11-16 | evals/2026-11-16/ | $0.95-1.19 | 1248.2 |  |
| qwen3p8-2p4t-a95b | I2 (IV2-RG4) | medium | 2 | 2026-11-20 | evals/2026-11-20/ | $0.30-0.68 | 1260.4 |  |
| qwen3p8-2p4t-a95b | I2 (IV2-RG4) | xhigh | 2 | 2026-11-20 | evals/2026-11-20/ | $0.95-1.19 | 1342.2 |  |
| qwen3p8-2p4t-a95b | IR (T3) | medium | n.t. | n.t. | evals/2026-11-16/ | $0.30-0.68 | n.t. |  |
| qwen3p8-2p4t-a95b | IR (T3) | xhigh | 2 | 2026-11-18 | evals/2026-11-16/ | $0.95-1.19 | 211.2 |  |
| qwen3p8-2p4t-a95b | O (T1) | medium | 1 | 2026-11-17 | evals/2026-11-16/ | $0.30-0.68 | 119.2 |  |
| qwen3p8-2p4t-a95b | O (T1) | xhigh | 2 | 2026-11-17 | evals/2026-11-16/ | $0.95-1.19 | 123.5 |  |
| qwen3p8-max | D (D1) | high | n.t. | 2026-12-04 | evals/2026-12-04/ | $1.25 | n.t. |  |
| qwen3p8-max | D (D1) | max | n.t. | 2026-12-04 | evals/2026-12-04/ | $1.71 | n.t. |  |
| qwen3p8-max | DR2 (T4V2) | default | n.t. | 2026-12-04 | evals/2026-12-04/ | $1.25 | n.t. | first measured 2026-09-30 (gw) (design depth, never orchestrator); CSV:66 row-level label says high; campaign run dirs say default |
| qwen3p8-max | IR (T3) | high | n.t. | 2026-12-04 | evals/2026-12-04/ | $1.25 | n.t. |  |
| qwen3p8-max | IR (T3) | max | n.t. | 2026-12-04 | evals/2026-12-04/ | $1.71 | n.t. |  |
| qwen3p8-max | O (T1) | default | n.t. | 2026-12-04 | evals/2026-12-04/ | $1.25 | n.t. | CSV:66/:67 row-level labels high/max; campaign run dir says default; $1.71 max-row cost stays on the D max cell |
| qwen3p8-max | O (T1) | n.t. | n.t. | 2026-09-30 | docs/EVALS-AGGREGATE.md | n.t. | n.t. | fabricated a green baseline (gw) |
| qwen4-max | D (D1) | high | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.18 | n.t. |  |
| qwen4-max | D (D1) | max | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.36 | n.t. |  |
| qwen4-max | DR2 (T4V2) | default | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.18 | n.t. | CSV:64 row-level label says high; campaign run dirs say default |
| qwen4-max | IR (T3) | high | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.18 | n.t. |  |
| qwen4-max | IR (T3) | max | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.36 | n.t. | "verified" FP dispute, probe-refuted (2026-12-04) |
| qwen4-max | O (T1) | default | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.18 | n.t. | CSV:64 row-level label says high; campaign run dirs say default |
| ultramarine-1-flash-us | D (D1) | high | n.t. | 2026-12-04 | evals/2026-12-04/ | n.t. | n.t. |  |
| ultramarine-1-flash-us | DR2 (T4V2) | default | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.077 | n.t. |  |
| ultramarine-1-flash-us | I2 (IV2-RG4) | default | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.077 | n.t. |  |
| ultramarine-1-flash-us | IR (T3) | default | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.077 | n.t. |  |
| ultramarine-1-flash-us | O (T1) | default | n.t. | 2026-12-04 | evals/2026-12-04/ | $0.077 | n.t. |  |

**Line of sight: 43 distinct models, 361 measured-cell rows; Cost/task filled 334, n.t. 27; Tokens/run filled 202, n.t. 159.**

Version and source reconciliation: all 2026-12-04 DR2 cells are T4V2 — the campaign JSONs (`evals/complete-grid-2026-12-04.json`, `newmodels-*.json`) launch task `T4V2` and `evals/2026-12-04/SCORER-SPEC.md` pins the public `docs/RUBRIC-T4V2.md`; the CSV's `DR-v3` column duplicates those values on those rows and is not a separate version there. The only genuine T4V3 cells are minimax-m3p1-flash `xhigh` (13.5 official) and claude-sonnet-5.5 `high` (13.5, unofficial, one family), both 2026-11-19 (`evals/2026-11-19/RESULTS.md` §7.2). I2 cells are IV2-RG3 through 2026-11-18 and IV2-RG4 from 2026-11-19 onward, including the full 2026-12-04 sweep, now complete in Table A for gemini-4-hydrogen too (O/DR2 default from `complete-grid-2026-12-04.json` logs 027–028; I2-RG4 default and D/IR high from `newmodels-depth-2026-12-04.json` logs 007–009; `grid2-scores.csv:78`). Where sources disagree the per-cell record wins: `gpt-6-astra` (2026-11-17) and `claude-fable-5` (2026-11-17) are in Table A despite the aggregate's price-rejection; `docs/COMPARATORS.md` §2026-11-20 records fable-5.2 as screened in the 2026-11-20 catch-up campaign (n=1, O/IR only); grid2's short name `kimi` resolves to `kimi-k3p1-pro` (`evals/2026-11-16/grid2-costs.tsv`), and grid2's `muse` is `muse-spark-open` (2026-11-17 run titles), a different id from `muse-spark` (2026-10-16). Re-measurements of one cell (grok-4.7 IR/DR2/O on 2026-11-20, 2026-11-23 and 2026-12-05) share a row with all dates listed.

### Diagnostic runs (not decision-bench cells)

- `evals/2026-11-21/AB-RESULTS.md` and `evals/2026-11-21/HOLDOUT-RESULTS.md`: the five-task workflow A/B (arms A/B/C; verdict TIE, no selection change) and holdout probes; scored on their own task rubrics, never on O/IR/DR2/I2/D. They are not in Table A, and the 2026-11-21 `grok-4.6` note comes from `evals/2026-11-21/ab/DEVIATIONS.md`.
- `noise-haiku-2026-11-20` (four identical haiku-default runs per bench; `evals/2026-11-20/noise-mde.tsv`): an MDE meter, not model coverage — excluded from Table A's run counts and dates.
- `evals/2026-11-19/RESULTS.md` §7 phase-3 RG4/T4V3 runs were unscored on the day; their phase-4 scores are the 2026-11-19/2026-11-20 rows above.
- 2026-12-04 nemotron lightning/ultra: provider down, three attempts, no scored cell (recorded in `docs/EVALS-AGGREGATE.md` §2026-12-04).

## B. Catalog pulls (freshness anchor)

| Pull date | Source | Entries | Noted new families |
|---|---|---|---|
| 2026-12-04 | `opencode models ai-gateway-misc --verbose` — scoped pull, recorded in `evals/complete-grid-2026-12-04.prices.json` (`fetched_at` 2026-12-04T20:29:04Z) | 1 priced entry (`ai-gateway-misc/amazon-ergo-1.0`) | none — scoped to one provider for that day's run, not a full-catalog sweep |
| 2026-12-08 | `opencode models` (full live catalog) — recorded from live pull — not reproducible from the repo | 140 | none of the new entries is a current-generation contender; `claude-opus-5.5`, `claude-sonnet-5.5`, `claude-haiku-5.5` and `claude-fable-5.2` are now also listed under `ai-gateway-anthropic` (provider duplicates of tested families — relevant to the cheapest-of-three-gates price rule) |

The catalog pull happens at campaign start (README "Pricing" rule); its result is recorded here at close.

## C. Catalog models not evaluated — decision record

| Model (family, all provider ids) | First seen | Decision | Reason | Date |
|---|---|---|---|---|
| gpt-5.6-luna (github-copilot, ai-gateway-openai) | 2026-11-30 (excluded session) | not evaluated — no role contention documented yet | no decision-bench cell; appears only as an excluded session in `evals/context-profile.tsv` (snapshot 2026-11-30) | 2026-12-08 |
| gpt-5.6-sol (github-copilot, ai-gateway-openai) | 2026-11-30 (excluded session) | not evaluated — no role contention documented yet | no decision-bench cell; appears only as an excluded session in `evals/context-profile.tsv` (snapshot 2026-11-30) | 2026-12-08 |
| gpt-5.2, gpt-5.3-codex (ai-gateway-openai + github-copilot), gpt-5.4, gpt-5.4-mini, gpt-5.4-nano, gpt-5.5, gpt-5-codex (ai-gateway-openai) | 2026-12-08 | not evaluated — superseded generation | older OpenAI line, superseded by the tested gpt-6.x line (`docs/EVALS-AGGREGATE.md`) | 2026-12-08 |
| claude-fable-5.1 (github-copilot, ai-gateway-anthropic) | 2026-09-29 (aggregate keep-out) | not evaluated — older sibling of tested fable-5.2 | "too expensive", never measured (`docs/COMPARATORS.md` 2026-11-25); Table A's `claude-fable-5` is the distinct 2026-11-17 grid2 id | 2026-12-08 |
| claude-opus-4.5, claude-opus-4.6, claude-opus-4.7, claude-opus-4.8, claude-sonnet-4.6, claude-haiku-4.5 (ai-gateway-anthropic + github-copilot) | 2026-12-08 | not evaluated — superseded generation | older Claude generation; tested 5.5 line holds the measured cells | 2026-12-08 |
| claude-opus-5 (ai-gateway-anthropic) | 2026-12-08 | not evaluated — no decision recorded yet | catalog-only listing; session use but no bench cell | 2026-12-08 |
| claude-sonnet-5 (ai-gateway-anthropic, github-copilot) | 2026-12-08 | not evaluated — no decision recorded yet | catalog-only listing; 5.5 is the tested id | 2026-12-08 |
| grok-4.6 (github-copilot) | 2026-11-21 | not evaluated — catalog backup only | grok-4.7 absent from the catalog (evals/2026-11-21/ab/DEVIATIONS.md:4); grok-4.6 kept as untested backup | 2026-12-08 |
| kimi-k2.7-code (ai-gateway-misc; fw-kimi-k2.7-code in `evals/context-profile.tsv`) | 2026-11-30 (excluded session) | not evaluated — older generation, never contended | excluded session only; kimi-k3 / kimi-k3p1-pro are the tested families | 2026-12-08 |
| cohere-command-a (ai-gateway-misc) | 2026-12-08 | not evaluated — no decision recorded yet | catalog-only listing | 2026-12-08 |
| mai-code-1.1-flash (github-copilot) | 2026-11-30 (excluded session) | not evaluated — older generation, never contended | excluded session only; mai-code-2 and -flash were screened 2026-11-22 | 2026-12-08 |
| deepseek-v4-flash, deepseek-v4-flash-0731 (ai-gateway-misc) | 2026-12-08 | not evaluated — no decision recorded yet | catalog-only; distinct from the v4.1 flash line in Table A | 2026-12-08 |
| fw-deepseek-v4.1-flash (ai-gateway-misc alias, non-1017) | 2026-12-04 | retired (2026-12-04) | provider cut; the 2026-12-04 replacement sweep superseded it (`evals/2026-12-04/`, `docs/EVALS-AGGREGATE.md` §2026-12-04). Its earlier measured cells remain in Table A | 2026-12-04 |
| glm-5p3 / fw-glm-5.3 non-flash (fireworks + ai-gateway-misc) | 2026-10-14 (measured) | not evaluated — dominated (measured 2026-10-14, no role) | ~10× flash cost, outscored by glm-5p3-flash; measured cells stay in Table A | 2026-12-08 |

`-priority`, routers, `*-flex`, `*-spot`, `*-ultrafast` and `*-fast` serving variants are excluded from this table and from the catalog gap check — they are routing aliases of the families above, not distinct models. Every other 2026-12-08 catalog family (140 entries, 74 base names before the alias de-duplication above — the 74 figure is recorded from a live pull — not reproducible from the repo, no in-tree derivation) is either in Table A or in this table.

## D. Catalog rates ($/MTok)

| Model (family) | Provider(s) | In $/MTok | Cache-read $/MTok | Out $/MTok | Blended $/MTok | As-of | Source |
|---|---|---|---|---|---|---|---|
| amazon-ergo-1.0 | ai-gateway-misc/amazon-ergo-1.0 | $1.0 | $0.03 | $3.0 | n.t. | 2026-12-04 | evals/complete-grid-2026-12-04.prices.json (fetched 2026-12-04T20:29:04Z) |
| claude-fable-5 | github-copilot | n.t. | n.t. | n.t. | n.t. | n.t. | no aggregate price row for `claude-fable-5` (`claude-fable-5.1` is a distinct older sibling) |
| claude-fable-5.2 | github-copilot | n.t. | n.t. | n.t. | n.t. | n.t. | no aggregate price row |
| claude-haiku-5.5 | copilot | ~$0.75 | n.t. | ~$3.75 | ~$0.39 | 2026-10-07 | docs/EVALS-AGGREGATE.md — Roles |
| claude-opus-5.5 | copilot | $4 | n.t. | $20 | $1.95 | 2026-09-29 | docs/EVALS-AGGREGATE.md — Roles |
| claude-sonnet-5.5 | copilot | $2 | $0.10 (note dated 2026-10-08; cut from $0.20) | $10 | $0.975 | 2026-09-29 | docs/EVALS-AGGREGATE.md — Roles |
| deepseek-v4p1-flash | fireworks | $0.22 | n.t. | $0.66 | $0.082 | 2026-10-14 | docs/EVALS-AGGREGATE.md — Roles |
| deepseek-v4p1-flash-1017 | fireworks | n.t. | n.t. | n.t. | n.t. | 2026-10-19 | docs/EVALS-AGGREGATE.md — Roles (snapshot pricing) |
| ember-1 | fireworks | n.t. | n.t. | n.t. | n.t. | 2026-10-07 | docs/EVALS-AGGREGATE.md — kept out (partial grid) |
| fw-deepseek-v4-pro | gateway | $1.42 | n.t. | $2.83 | $0.513 | 2026-09-30 | docs/EVALS-AGGREGATE.md — Roles |
| gemini-3.8-flash | copilot (`github-copilot/gemini-3-8-flash`) | n.t. | n.t. | n.t. | n.t. | n.t. | no aggregate price row (per-task table only) |
| gemini-4-argon | copilot | n.t. | n.t. | n.t. | n.t. | 2026-10-14 | docs/EVALS-AGGREGATE.md — kept out (Copilot rate) |
| gemini-4-carbon | copilot | n.t. | n.t. | n.t. | n.t. | 2026-11-10 | docs/EVALS-AGGREGATE.md — kept out (DB-recorded costs) |
| gemini-4-hydrogen | copilot | n.t. | n.t. | n.t. | n.t. | 2026-11-13 | docs/EVALS-AGGREGATE.md — Roles (DB-recorded costs) |
| gemini-4-neon | github-copilot | n.t. | n.t. | n.t. | n.t. | n.t. | no aggregate price row |
| glm-5p3 (non-flash) | gateway (`fw-glm-5.3`) | $1.14 | n.t. | $3.58 | $0.566 | 2026-10-14 | docs/EVALS-AGGREGATE.md — kept out |
| glm-5p3-flash | fireworks (`fw-glm-5.3-flash`) | $0.15 | n.t. | $0.50 | $0.078 | 2026-10-16 | docs/EVALS-AGGREGATE.md — Roles |
| gpt-5.6-terra | copilot | $2 | n.t. | $12 | $1.03 | 2026-09-29 | docs/EVALS-AGGREGATE.md — kept out |
| gpt-6-astra | gateway | $7.40 | n.t. | $37 | $3.89 | 2026-09-30 | docs/EVALS-AGGREGATE.md — rejected on price without a run |
| gpt-6-luna | gateway | $0.074 | n.t. | $0.37 | $0.039 | 2026-09-30 (gw) | docs/EVALS-AGGREGATE.md — kept out |
| gpt-6-sol | copilot | $2 | n.t. | $10 | $1.15 | 2026-09-29 | docs/EVALS-AGGREGATE.md — kept out |
| gpt-6.1-sol | copilot | $2 | n.t. | $10 | $0.975 | 2026-10-14 | docs/EVALS-AGGREGATE.md — Roles |
| gpt-6.1-terra | copilot | n.t. | n.t. | n.t. | n.t. | 2026-10-26 | docs/EVALS-AGGREGATE.md — kept out |
| gpt-6.2-astra | github-copilot | n.t. | n.t. | n.t. | n.t. | n.t. | no aggregate price row (`gpt-6-astra` is a distinct prior id) |
| gpt-6.2-sol | copilot (`github-copilot/gpt-6-2-sol`) | n.t. | n.t. | n.t. | n.t. | n.t. | no aggregate price row |
| grok-4-20-reasoning | gateway | $1.48 | n.t. | $4.44 | $0.629 | 2026-09-30 (gw) | docs/EVALS-AGGREGATE.md — kept out |
| grok-4.7 | copilot (`github-copilot/grok-4.7`) | $2 | n.t. | $6 | $1.08 | 2026-09-29 | docs/EVALS-AGGREGATE.md — kept out |
| hy4-flash | fireworks-ai/accounts/fireworks/models/hy4-flash | n.t. | n.t. | n.t. | n.t. | n.t. | no aggregate price row (production price curve pending) |
| inkling-2-mini | fireworks-ai/accounts/fireworks/models/inkling-2-mini | n.t. | n.t. | n.t. | n.t. | n.t. | no aggregate price row |
| inkling-2-small | fireworks-ai/accounts/fireworks/models/inkling-2-small | n.t. | n.t. | n.t. | n.t. | n.t. | no aggregate price row |
| kimi-k3 | copilot | $3 | n.t. | $15 | $1.58 | 2026-09-29 | docs/EVALS-AGGREGATE.md — kept out |
| kimi-k3p1-pro | fireworks-ai/accounts/fireworks/models/kimi-k3p1-pro | n.t. | n.t. | n.t. | n.t. | n.t. | no aggregate price row |
| mai-code-2 | github-copilot/mai-code-2 | n.t. | n.t. | n.t. | n.t. | n.t. | no aggregate price row |
| mai-code-2-flash | github-copilot/mai-code-2-flash | n.t. | n.t. | n.t. | n.t. | n.t. | no aggregate price row |
| minimax-m3 | fireworks | $0.30 | n.t. | $1.20 | $0.165 | 2026-09-30 (gw) | docs/EVALS-AGGREGATE.md — kept out |
| minimax-m3p1-flash | fireworks | n.t. | n.t. | n.t. | n.t. | 2026-10-23 | docs/EVALS-AGGREGATE.md — kept out |
| muse-spark | fireworks | $1.25 | n.t. | $4.25 | $0.575 | 2026-10-16 | docs/EVALS-AGGREGATE.md — kept out |
| muse-spark-open | fireworks-ai/accounts/fireworks/models/muse-spark-open | n.t. | n.t. | n.t. | n.t. | n.t. | no aggregate price row (`muse-spark` is a distinct prior id) |
| nemotron-lightning-3p5-30b-a3b | fireworks | $0.05 | n.t. | $0.20 | $0.028 | 2026-09-30 (nemotron) | docs/EVALS-AGGREGATE.md — kept out |
| qwen3p8-2p4t-a95b | fireworks | $2 | n.t. | $6 | $0.888 | 2026-09-30 | docs/EVALS-AGGREGATE.md — Roles |
| qwen3p8-max | fireworks | $2 | n.t. | $6 | $0.888 | 2026-09-30 (gw) | docs/EVALS-AGGREGATE.md — kept out |
| qwen4-max | fireworks-ai/accounts/fireworks/models/qwen4-max | n.t. | n.t. | n.t. | n.t. | n.t. | no aggregate price row |
| ultramarine-1-flash-us | fireworks-ai/accounts/fireworks/models/ultramarine-1-flash-us | n.t. | n.t. | n.t. | n.t. | n.t. | no aggregate price row |

Blended = 0.20·in + 0.75·cache-read + 0.05·out per README "Pricing"; figures are the checked-date catalog rates on the provider used, and re-pulling happens at campaign start (README rule).
