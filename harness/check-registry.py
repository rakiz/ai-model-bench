#!/usr/bin/env python3
"""Fail-closed self-verifier for the tested-models coverage registry.

Recomputes docs/MODELS-TESTED.md's Table A header counts; cross-checks
machine-traceable cost figures against grid2-scores.csv's cost_per_task_est,
CATCHUP-RESULTS.md section 4 and run-ops.tsv's per-run cost_usd; recomputes
tokens/run means from run-ops.tsv (DNF attempts included when a token total
exists, noise-haiku and smoke runs excluded); and verifies every dated
evals/<dir>/ pointer, campaign file pointer and priced catalog source.

Figures transcribed from manual notes or non-machine sources are counted as
manual, never silently accepted as verified. A disagreeing recomputation, a
missing source or a broken pointer is a mismatch and exits 1.
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REGISTRY = ROOT / "docs/MODELS-TESTED.md"
RUBRIC = ROOT / "docs/RUBRIC-T4V2.md"
SCORES = ROOT / "evals/2026-11-16/grid2-scores.csv"
GRID_COSTS = ROOT / "evals/2026-11-16/grid2-costs.tsv"
OPS = ROOT / "evals/2026-11-16/run-ops.tsv"
CATCHUP = ROOT / "evals/2026-11-20/CATCHUP-RESULTS.md"
PRICES = (
    ROOT / "evals/complete-grid-2026-12-04.prices.json",
    ROOT / "evals/newmodels-depth-2026-12-04.prices.json",
)

# Registry model id -> short ids used as run-ops.tsv model values and grid2
# rows. "kimi" is the 2026-11-16 grid2 short id for kimi-k3p1-pro (registry,
# "Version and source reconciliation"); kimi-k3 has its own grid2 rows.
ALIASES = {
    "claude-haiku-5.5": ("haiku",),
    "claude-sonnet-5.5": ("sonnet",),
    "claude-opus-5.5": ("opus",),
    "claude-fable-5": ("fable",),
    "deepseek-v4p1-flash": ("dsflash",),
    "deepseek-v4p1-flash-1017": ("1017",),
    "deepseek-v4p1-flash-1017 (fw alias)": ("1017",),
    "gemini-3.8-flash": ("gem38",),
    "gemini-4-hydrogen": ("hydrogen",),
    "gemini-4-argon": ("argon",),
    "gemini-4-carbon": ("carbon",),
    "glm-5p3-flash": ("glm",),
    "gpt-6.1-terra": ("terra",),
    "gpt-6.1-sol": ("sol",),
    "gpt-6.2-sol": ("gpt-6.2-sol",),
    "gpt-6-astra": ("astra",),
    "grok-4.7": ("grok",),
    "hy4-flash": ("hy4",),
    "inkling-2-small": ("inkling-small",),
    "inkling-2-mini": ("inkling-mini",),
    "kimi-k3": ("kimi-k3",),
    "kimi-k3p1-pro": ("kimi-k3p1", "kimi"),
    "mai-code-2": ("mai-code-2",),
    "mai-code-2-flash": ("mai-code-2-flash",),
    "minimax-m3": ("minimax-m3",),
    "minimax-m3p1-flash": ("minimax",),
    "muse-spark-open": ("muse",),
    "qwen3p8-2p4t-a95b": ("qwen",),
    "qwen3p8-max": ("qwen3p8-max",),
    "qwen4-max": ("qwen4-max",),
    "ultramarine-1-flash-us": ("ultramarine",),
    "amazon-ergo-1.0": ("ergo",),
    "ember-1": ("ember",),
}

CATCHUP_BENCH = {"O": "O", "IR": "IR", "DR2": "DR2", "I2": "I2-RG4", "D": "D"}
HEADER_RX = re.compile(
    r"\*\*Line of sight: (\d+) distinct models, (\d+) measured-cell rows; "
    r"Cost/task filled (\d+), n\.t\. (\d+); Tokens/run filled (\d+), n\.t\. (\d+)\.\*\*"
)
TOKEN_RX = re.compile(r"^(\d+(?:\.\d+)?)")
EXPLICIT_CSV_RX = re.compile(r"(?:CSV:|grid2-scores\.csv:)(\d+(?:/:?\d+)*)")
AMOUNT_RX = re.compile(r"\$(\d+(?:\.\d+)?)")


def norm(value: str) -> str:
    """Normalise a cost figure for comparison: $/~/space are presentation only."""
    return value.strip().replace("$", "").replace("~", "").replace(" ", "")


def cost_parts(cell: str) -> list[str]:
    """Split 'A / B (annotation)' into its machine-comparable figures."""
    return [norm(part) for part in cell.split("(")[0].split("/") if part.strip()]


def bench_code(cell: str) -> str | None:
    match = re.match(r"^(\w+)\s*\(([^)]+)\)", cell)
    return match.group(1) if match else None


def ops_bench(cell: str) -> str | None:
    match = re.match(r"^(\w+)\s*\(([^)]+)\)", cell)
    if not match:
        return None
    code, version = match.groups()
    if code == "I2":
        return "I2-RG4" if "RG4" in version else "I2"
    if code == "DR2":
        return "DR-v3" if "T4V3" in version else "DR2"
    return code if code in ("O", "IR", "D") else None


def table_a_rows(lines: list[str]) -> list[tuple[int, list[str]]]:
    start = next((i for i, line in enumerate(lines) if line.startswith("## A.")), None)
    if start is None:
        return []
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## B.")), len(lines))
    rows = []
    for lineno in range(start + 1, end):
        line = lines[lineno]
        if not line.startswith("| "):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 9 and cells[1] != "Bench (code + version)":
            rows.append((lineno + 1, cells))
    return rows


def catchup_table() -> dict[tuple[str, str], str]:
    lines = CATCHUP.read_text(encoding="utf-8").splitlines()
    start = next((i for i, line in enumerate(lines) if line.startswith("## 4.")), None)
    if start is None:
        return {}
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    table = {}
    for line in lines[start + 1:end]:
        if not line.startswith("| ") or "---" in line:
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) != 6 or cells[0] == "Model":
            continue
        for bench, value in zip(("O", "IR", "DR2", "I2-RG4", "D"), cells[1:]):
            if value not in ("—", "n.t.", ""):
                table[(cells[0], bench)] = norm(value)
    return table


def rounded_cost_usd(raw: str, places: int) -> Decimal | None:
    try:
        return Decimal(raw).quantize(Decimal(1).scaleb(-places))
    except (InvalidOperation, ValueError):
        return None


def main() -> int:
    issues: list[str] = []
    if not REGISTRY.is_file() or not RUBRIC.is_file():
        print("registry check: FAILED — registry or rubric path missing")
        return 1
    text = REGISTRY.read_text(encoding="utf-8")
    lines = text.splitlines()
    rows = table_a_rows(lines)
    if not rows:
        print("registry check: FAILED — no Table A rows parsed")
        return 1

    # (a) Header counts, recomputed from the rows themselves.
    header = HEADER_RX.search(text)
    computed = (
        len({cells[0] for _, cells in rows}),
        len(rows),
        sum(cells[6] != "n.t." for _, cells in rows),
        sum(cells[6] == "n.t." for _, cells in rows),
        sum(cells[7] != "n.t." for _, cells in rows),
        sum(cells[7] == "n.t." for _, cells in rows),
    )
    if not header:
        issues.append("header: 'Line of sight' count line missing or malformed")
    elif tuple(map(int, header.groups())) != computed:
        issues.append(
            f"header: claimed {header.groups()}, recomputed {computed} from Table A"
        )

    # Machine sources.
    for path in (SCORES, GRID_COSTS, OPS, CATCHUP, *PRICES):
        if not path.is_file():
            issues.append(f"source missing: {path.relative_to(ROOT).as_posix()}")
    if issues:
        for issue in issues:
            print("registry check:", issue)
        print(f"registry check: FAILED — {len(issues)} mismatch(es)")
        return 1

    scores_lines = SCORES.read_text(encoding="utf-8").splitlines()
    csv_values: dict[tuple[str, str], set[str]] = defaultdict(set)
    csv_values_any: dict[str, set[str]] = defaultdict(set)
    short_ids = {short for aliases in ALIASES.values() for short in aliases}
    for line_no, line in enumerate(scores_lines[1:], 2):
        row = next(csv.reader([line]))
        if len(row) < 8 or not row[7].strip():
            continue
        value = norm(row[7])
        if row[0] in short_ids:
            csv_values[(row[0], row[3])].add(value)
            csv_values_any[row[0]].add(value)

    ops_tokens: dict[tuple[str, str, str], list[float]] = defaultdict(list)
    ops_costs: dict[tuple[str, str, str], list[str]] = defaultdict(list)
    for row in csv.DictReader(OPS.open(encoding="utf-8", newline=""), delimiter="\t"):
        key = (row["model"], row["bench"], row["effort"])
        if not re.search(r"noise|smoke", row["title"], re.IGNORECASE):
            if row["cost_usd"]:
                ops_costs[key].append(row["cost_usd"])
            try:
                ops_tokens[key].append(float(row["tok_total"]) / 1000)
            except (TypeError, ValueError):
                pass  # DNF with no token total: no figure to aggregate
    catchup = catchup_table()

    auto = manual = 0
    cost_auto = token_auto = 0
    for lineno, cells in rows:
        model, bench_cell, effort, _, _, campaign, cost, tokens, notes = cells

        # (c) Dated evals/<dir>/ pointers and campaign file pointers.
        for directory in set(re.findall(r"evals/(\d{4}-\d{2}-\d{2})/", " | ".join(cells))):
            if not (ROOT / "evals" / directory).is_dir():
                issues.append(f"line {lineno}: evals/{directory}/ does not exist")
        for pointer in set(re.findall(r"evals/[A-Za-z0-9._-]+\.(?:json|md|tsv)", campaign)):
            if not (ROOT / pointer).is_file():
                issues.append(f"line {lineno}: campaign pointer {pointer} does not exist")

        # Explicit CSV-line cost citations in Notes are checked, not trusted.
        if AMOUNT_RX.search(notes) and EXPLICIT_CSV_RX.search(notes):
            cited_lines: set[int] = set()
            for group in EXPLICIT_CSV_RX.findall(notes):
                cited_lines.update(int(number.lstrip(":")) for number in group.split("/"))
            amounts = AMOUNT_RX.findall(notes)
            cited_text = " ".join(
                scores_lines[n - 1] for n in cited_lines if 1 <= n <= len(scores_lines)
            )
            for amount in amounts:
                if norm(amount) not in norm(cited_text):
                    issues.append(
                        f"line {lineno}: note cites ${amount} at CSV line(s) "
                        f"{sorted(cited_lines)} but the figure is absent there"
                    )

        # Cost figure: catch-up table, grid2 CSV column, or per-run cost_usd.
        if cost == "n.t.":
            pass
        else:
            bench = CATCHUP_BENCH.get(bench_code(bench_cell) or "", "")
            parts = cost_parts(cost)
            aliases = ALIASES.get(model, ())
            same = set()
            any_value = set()
            for alias in aliases:
                same |= csv_values.get((alias, effort), set())
                any_value |= csv_values_any.get(alias, set())
            if (model, bench) in catchup and norm(cost) == catchup[(model, bench)]:
                cost_auto += 1
                auto += 1
            elif parts and same and all(part in same for part in parts):
                cost_auto += 1
                auto += 1
            elif parts and any_value and all(part in any_value for part in parts):
                # Row-level cost convention: the campaign's one figure per
                # grid row is transcribed on every effort cell of that row.
                cost_auto += 1
                auto += 1
            elif "per run" in cost.lower() and parts:
                run_costs = []
                for alias in aliases:
                    run_costs.extend(ops_costs.get((alias, ops_bench(bench_cell), effort), []))
                decimals = max(len(part.split(".", 1)[1]) if "." in part else 0 for part in parts)
                rounded = {q for raw in run_costs if (q := rounded_cost_usd(raw, decimals)) is not None}
                if rounded and all(Decimal(part) in rounded for part in parts):
                    cost_auto += 1
                    auto += 1
                else:
                    issues.append(
                        f"line {lineno}: cost {cost} disagrees with run-ops.tsv "
                        f"per-run cost_usd {sorted(rounded)} for {model} {bench_cell} {effort}"
                    )
            else:
                manual += 1

        # Tokens/run: mean tok_total over the short id's run-ops.tsv rows for
        # that bench+effort (all dates, DNF-inclusive, noise/smoke excluded).
        if tokens == "n.t.":
            continue
        match = TOKEN_RX.match(tokens)
        value = float(match.group(1)) if match else None
        key_values = []
        for alias in ALIASES.get(model, ()):
            key_values.extend(ops_tokens.get((alias, ops_bench(bench_cell), effort), []))
        if value is None or not key_values:
            manual += 1
            continue
        recomputed = round(sum(key_values) / len(key_values), 1)
        if abs(recomputed - value) <= 0.05:
            token_auto += 1
            auto += 1
        else:
            issues.append(
                f"line {lineno}: tokens/run {tokens} != run-ops.tsv mean {recomputed} "
                f"({len(key_values)} rows) for {model} {bench_cell} {effort}"
            )

    # Section D's priced row must agree with both prices.json snapshots.
    section_d = next((i for i, line in enumerate(lines) if line.startswith("## D.")), 0)
    price_row = next(
        (line for line in lines[section_d:] if line.startswith("| amazon-ergo-1.0 |")), None
    )
    if not price_row:
        issues.append("Section D: amazon-ergo-1.0 price row missing")
    else:
        cells = [cell.strip() for cell in price_row.strip().strip("|").split("|")]
        try:
            claimed = tuple(float(norm(cell)) for cell in cells[2:5])
        except ValueError:
            claimed = None
        for path in PRICES:
            data = json.loads(path.read_text(encoding="utf-8"))
            priced = data["models"]["ai-gateway-misc/amazon-ergo-1.0"]
            actual = (
                float(priced["input"]),
                float(priced["cache_read"]),
                float(priced["output"]),
            )
            if claimed != actual:
                issues.append(
                    f"Section D: claimed rates {claimed} != {path.name} {actual}"
                )

    models, row_count = computed[0], computed[1]
    print(
        f"registry check: {auto} auto-verified ({cost_auto} cost, {token_auto} token), "
        f"{manual} manual, {len(issues)} mismatch(es)"
    )
    print(
        f"registry check: Table A {models} distinct models / {row_count} rows; "
        f"cost {computed[2]} filled / {computed[3]} n.t.; "
        f"tokens {computed[4]} filled / {computed[5]} n.t."
    )
    for issue in issues:
        print("registry check:", issue)
    if issues:
        print("registry check: FAILED")
        return 1
    print("registry check: OK — counts, pointers and traceable figures agree")
    return 0


if __name__ == "__main__":
    sys.exit(main())
