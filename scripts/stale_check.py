#!/usr/bin/env python3
"""Freshness check — flag dated facts whose re-check date has passed.

The skill tells its users to date every number and re-check it before relying on it
(SKILL.md output conventions; construction-delivery.md §3 "name the index"). This holds
the references to the same rule. Any reference may end with a "Dated facts" section:

    ## N. Dated facts

    | Fact | As of | Re-check by |
    | --- | --- | --- |
    | Mortenson Q3 2026 index | 2026-12-19 | 2027-03-31 |

This script reads every such table and reports rows whose "Re-check by" date is before
today (or before --today, for testing). Malformed dates always fail, because a freshness
table that cannot be read gives false comfort.

Usage:  python scripts/stale_check.py [--strict] [--today YYYY-MM-DD]
Exit 0 = nothing malformed (stale rows are warnings unless --strict). Stdlib only.
"""
from __future__ import annotations

import datetime as dt
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REFS = ROOT / "references"
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def dated_rows(text: str):
    """Yield (fact, as_of, recheck) from every table under a 'Dated facts' heading."""
    in_section = False
    for line in text.splitlines():
        if line.startswith("## "):
            in_section = "dated facts" in line.lower()
            continue
        if not in_section or not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 3 or cells[0].lower() == "fact" or set(cells[0]) <= set("- :"):
            continue
        yield cells[0], cells[1], cells[2]


def main(argv: list[str]) -> int:
    strict = "--strict" in argv
    today = dt.date.today()
    if "--today" in argv:
        today = dt.date.fromisoformat(argv[argv.index("--today") + 1])

    stale: list[str] = []
    bad: list[str] = []
    total = 0
    for path in sorted(REFS.glob("*.md")):
        for fact, as_of, recheck in dated_rows(path.read_text(encoding="utf-8")):
            total += 1
            if not (DATE.match(as_of) and DATE.match(recheck)):
                bad.append(f"{path.name}: {fact!r} has a malformed date ({as_of} / {recheck})")
                continue
            if dt.date.fromisoformat(recheck) < today:
                stale.append(f"{path.name}: {fact} (as of {as_of}, re-check by {recheck})")

    print(f"Freshness check: {total} dated facts, today = {today.isoformat()}")
    for line in bad:
        print(f"  FAIL {line}")
    for line in stale:
        print(f"  {'FAIL' if strict else 'warn'} stale: {line}")
    if not bad and not stale:
        print("  ok   every dated fact is inside its re-check window")
    if bad or (strict and stale):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
