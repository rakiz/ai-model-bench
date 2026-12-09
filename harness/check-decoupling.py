#!/usr/bin/env python3
"""Repo-owned decoupling gate for the public bench.

Scans the LIVE bench surface for (a) the consumer's roster/seat vocabulary —
never allowed on a measurement page — and (b) the 22 machine/host leak
patterns vendored from the original private source repository. Live code,
notes and captured text under harness/, tracked fixtures/, docs/ and the root,
plus .githooks/pre-commit, LICENSE and .gitignore, are in scope; historical
archives (docs/HISTORY/, evals/ dated dirs and logs) are frozen. LICENSE's
copyright line is the one deliberate identity exception (the kit's R9
carve-out style); it is the owner's authorship claim, not a machine leak.

Exit 0 = clean, 1 = at least one forbidden hit. Read-only.
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Consumer assignment vocabulary. Hyphenated tokens are the signal: ordinary
# English "strong review" or "deep defects" is not a rung name. The four-tier
# names (cheap/strong/alt/deep) and the arbiter special seat are the consumer's
# current roster; the older names stay banned so stale consumer text is caught.
RUNG_TOKENS = (
    "cheap-code", "strong-code", "alt-code", "deep-code",
    "strong-code-alternative", "strong-code-alternative2",
    "cheap-design", "strong-design", "alt-design", "deep-design",
    "strong-design-alternative", "strong-design-alternative2",
    "cheap-design-review", "strong-design-review", "alt-design-review",
    "strong-design-review-alternative", "strong-design-review-alternative2",
    "cheap-review", "strong-review", "alt-review", "deep-review",
    "strong-review-alternative", "strong-review-alternative2",
    "cheap-mech", "cheap-explore", "deep-consult", "deep-design-review",
    "arbiter",
)
VOCAB_TOKENS = RUNG_TOKENS + ("roster", "seat", "rung", "decided-on",
                              "dev-workflow-kit", "fallback",
                              "vacated", "owner-validated")
VOCAB = re.compile(
    r"\b(?:" + "|".join(re.escape(t) for t in sorted(VOCAB_TOKENS, key=len, reverse=True))
    + r")s?\b|\bverdict\s*:|`deep`|`explore`|\bdeep\s+arm\b",
    re.IGNORECASE,
)

# Vendored from the original private source repository (LEAK_PATTERNS).
# Kept local so this bench gates itself without reaching into another repo.
LEAK_PATTERNS = [
    ("/Users/sebastien.mendez", re.compile(r"/Users/sebastien\.mendez")),
    ("sebastien.mendez", re.compile(r"sebastien\.mendez")),
    ("mendez [case-insensitive]", re.compile(r"mendez", re.IGNORECASE)),
    ("donrakiz", re.compile(r"donrakiz", re.IGNORECASE)),
    ("_smb._tcp", re.compile(r"_smb\._tcp", re.IGNORECASE)),
    ("Rossak", re.compile(r"Rossak", re.IGNORECASE)),
    ("IX._smb", re.compile(r"IX\._smb", re.IGNORECASE)),
    ("/Volumes/ebooks", re.compile(r"/Volumes/ebooks", re.IGNORECASE)),
    ("/Volumes/rakiz", re.compile(r"/Volumes/rakiz", re.IGNORECASE)),
    ("/Volumes/torrents", re.compile(r"/Volumes/torrents", re.IGNORECASE)),
    ("MongoDB IT Self Service", re.compile(r"MongoDB IT Self Service", re.IGNORECASE)),
    ("com.apple (xattr/provenance)", re.compile(r"com\.apple", re.IGNORECASE)),
    ("sebastien [case-insensitive, typo paths]", re.compile(r"sebastien", re.IGNORECASE)),
    ("M-M2F74HXTVH [mac hostname]", re.compile(r"M-M2F74HXTVH", re.IGNORECASE)),
    ("m1pgz3y90k34xd8h1b4tdkqw0000gp [temp GUID]",
     re.compile(r"m1pgz3y90k34xd8h1b4tdkqw0000gp", re.IGNORECASE)),
    ("ses_<16+> [opencode session ID]", re.compile(r"ses_[A-Za-z0-9]{16,}")),
    ("IA-tooling [working-dir scheme]", re.compile(r"IA-tooling", re.IGNORECASE)),
    ("code_projects [working-dir scheme]", re.compile(r"code_projects", re.IGNORECASE)),
    ("corporate-managed [employer narrative]", re.compile(r"corporate-managed", re.IGNORECASE)),
    ("m1pgz3y [mutated temp hash]", re.compile(r"m1pgz3y", re.IGNORECASE)),
    ("d8h1b4tdkqw0000gp [mutated temp hash]", re.compile(r"d8h1b4tdkqw0000gp", re.IGNORECASE)),
    ("/var/folders/k0 [temp path]", re.compile(r"/var/folders/k0", re.IGNORECASE)),
]

# The only baked-in exception: README.md:7 states that dated RESULT pages'
# "roster"/"seats" mentions are one consumer's context, not bench method.
ALLOWED = {("README.md", 7): {"roster", "seats", "seat"}}


def live_files() -> tuple[list[str], list[str]]:
    """Tracked files on the live surface; untracked in-progress files are noted."""
    tracked = set(subprocess.check_output(["git", "-C", str(ROOT), "ls-files"],
                                          text=True).splitlines())
    all_files = ["README.md", "index.html"]
    # Live code, notes and captured text: no data files from evals/.
    for ext in ("py", "sh", "out", "log", "txt", "json", "md", "tmpl"):
        all_files += [p.relative_to(ROOT).as_posix()
                      for p in sorted(ROOT.glob(f"harness/**/*.{ext}"))]
    for ext in ("md", "out", "log", "txt", "json"):
        all_files += [p.relative_to(ROOT).as_posix()
                      for p in sorted(ROOT.glob(f"docs/*.{ext}"))
                      if "HISTORY" not in p.parts]
    for ext in ("md", "out", "log", "txt", "json"):
        all_files += [p.relative_to(ROOT).as_posix()
                      for p in sorted(ROOT.glob(f"*.{ext}"))]
    # Held-out fixtures are tracked evidence: every tracked file under fixtures/
    # is live text for this gate (including source, CSVs and briefs).
    all_files += [p for p in tracked if p.startswith("fixtures/")]
    # Repository config and the commit hook are live files, not data; LICENSE's
    # copyright line is the deliberate identity carve-out (module docstring).
    all_files += [".githooks/pre-commit", "LICENSE", ".gitignore"]
    # README.md is listed explicitly above; keep one entry per path so the
    # allowed-exception line mapping is applied exactly once.
    all_files = list(dict.fromkeys(all_files))
    # evals/ dated dirs and logs never appear in the globs above. This gate's
    # own source defines the banned tokens, so it cannot be its own target.
    self_rel = Path(__file__).resolve().relative_to(ROOT).as_posix()
    kept = [f for f in all_files if f in tracked and f != self_rel]
    skipped = [f for f in all_files if f not in tracked and f != self_rel]
    return kept, skipped


def main() -> int:
    kept, skipped = live_files()
    issues: list[str] = []
    vocab_hits = leak_hits = 0
    for rel in kept:
        text = (ROOT / rel).read_text(encoding="utf-8", errors="replace")
        for lineno, line in enumerate(text.splitlines(), 1):
            allowed = ALLOWED.get((rel, lineno), set())
            for m in VOCAB.finditer(line):
                token = m.group().strip("`").lower()
                if token in allowed:
                    continue
                vocab_hits += 1
                issues.append(f"{rel}:{lineno}: consumer vocabulary {m.group()!r}")
            for name, rx in LEAK_PATTERNS:
                if rx.search(line):
                    leak_hits += 1
                    issues.append(f"{rel}:{lineno}: leak pattern {name!r}")
    print(f"decoupling gate: {len(kept)} live files, {len(LEAK_PATTERNS)} leak patterns, "
          f"{len(ALLOWED)} allowed exception(s)")
    if skipped:
        print("note: untracked in-progress files skipped: " + ", ".join(skipped))
    for issue in issues:
        print(issue)
    if issues:
        print(f"decoupling gate: FAILED — {vocab_hits} vocabulary hits, {leak_hits} leak hits")
        return 1
    print("decoupling gate: OK — no consumer vocabulary, no leak patterns")
    return 0


if __name__ == "__main__":
    sys.exit(main())
