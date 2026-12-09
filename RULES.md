# RULES.md — operating invariants for ai-model-bench

`MUST`, `MUST NOT`, `NEVER` and `MAY` carry RFC 2119 meanings. These guardrails bind this repository and every campaign run from it. They are a strict minimum: no external workflow machinery, no kit-format files, no design ledger, no separate conventions or contribution documents.

1. **Cross-bench policy (R1).** Scores MUST NOT be compared across versions of a bench (`docs/PROTOCOL.md` §2 rule 3). A bare bench code is NEVER sufficient: every score MUST cite the version actually run (`O (T1)`, `IR (T3)`, `DR2 (T4V2 or T4V3)`, `I2 (IV2-RG4)`, `D (D1)`). External benchmarks are screeners only, NEVER score-comparable with these benches.
2. **DNF (R2).** A DNF MUST NOT be scored 0. DNF attempts MUST be excluded from run counts and listed with a DNF note; they MUST be re-run before a cell is closed.
3. **Costs and traces (R3).** Costs MUST be measured from run evidence, NEVER derived from catalog prices. `n.t.` means not traced; it MUST NOT be replaced by an estimate or an invented run count.
4. **Panel independence (R4).** A model family MUST NOT score its own runs. Panel scoring MUST be family-independent; self-family readings MAY be recorded but MUST be excluded from means.
5. **Live surface (R5).** Live pages MUST carry zero consumer assignment vocabulary; `harness/check-decoupling.py` MUST pass. Dated `RESULTS.md` pages are frozen historical evidence and MUST NOT be edited (a correction lands in a new dated report).
6. **Registry (R6).** `docs/MODELS-TESTED.md` MUST be updated before a campaign is closed (`docs/PROTOCOL.md` §6 step 9); `harness/check-registry.py` MUST pass before close.
7. **Authorization (R7).** No commit without the owner's explicit go on the shown diff. A push is NEVER covered by a commit authorization: every push needs its own one-per-push explicit authorization.
8. **Data conventions (R8).** Dates are ISO `YYYY-MM-DD`. Published tables carry version-pinned bench codes. `n.t.` means not traced (see R3). Tables are Markdown, English-only. The `evals/` top level MUST NOT hold `.md` files; each dated campaign keeps its `RESULTS.md` embedded with its data.
9. **Frozen corpus (R9).** Frozen evidence (evals/ dated dirs, *.logs) and the docs/HISTORY/ archive MAY reference the kit repository by name — they are historical records, not live references. Live pages carry zero.
