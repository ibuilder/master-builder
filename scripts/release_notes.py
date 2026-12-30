#!/usr/bin/env python3
"""Print the tag or the notes for the GitHub release of the current version.

The version is the top entry in CHANGELOG.md, the same one build.py stamps on
the bundle. Notes come from docs/releases/vX.Y.Z.md when that file exists (for
a release that spans several changelog entries) and otherwise from the entry
itself.

Usage:  python scripts/release_notes.py [--tag]
Stdlib only.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO_URL = "https://github.com/ibuilder/master-builder"
ENTRY = re.compile(r"^##\s*\[(\d+\.\d+\.\d+)\][^\n]*\n", re.M)


def latest_entry() -> tuple[str, str]:
    text = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    entries = list(ENTRY.finditer(text))
    if not entries:
        raise SystemExit("CHANGELOG.md has no '## [X.Y.Z]' entry")
    first = entries[0]
    end = entries[1].start() if len(entries) > 1 else len(text)
    return f"v{first.group(1)}", text[first.end():end].strip()


def notes(tag: str, entry: str) -> str:
    custom = ROOT / "docs" / "releases" / f"{tag}.md"
    if custom.is_file():
        return custom.read_text(encoding="utf-8").strip()
    if not entry:
        raise SystemExit(f"CHANGELOG.md entry for {tag} is empty")
    return f"{entry}\n\nFull history: [CHANGELOG.md]({REPO_URL}/blob/{tag}/CHANGELOG.md)"


def main(argv: list[str]) -> int:
    tag, entry = latest_entry()
    out = tag if "--tag" in argv else notes(tag, entry)
    if not out:
        raise SystemExit(f"Release notes for {tag} are empty")
    sys.stdout.buffer.write((out + "\n").encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
