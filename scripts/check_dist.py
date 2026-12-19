#!/usr/bin/env python3
"""Prove the committed dist/ and plugin/ trees match a fresh build of the source.

Text files are compared byte for byte. The two zip packages are compared by
*contents* — the same member names, in the same order, with the same bytes — not
by their compressed bytes, because DEFLATE output differs between zlib builds
(stock zlib vs zlib-ng, which Fedora and some Python distributions ship). Byte
equality on the zip would fail for those contributors even when nothing changed.

Run after `python scripts/build.py` in a clean checkout:

    python scripts/build.py && python scripts/check_dist.py

Exit 0 = in sync. Stdlib only.
"""
from __future__ import annotations

import io
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ZIPS = ["dist/master-builder.skill", "dist/master-builder.zip"]


def git(*args: str) -> bytes:
    return subprocess.run(["git", *args], cwd=ROOT, check=True, capture_output=True).stdout


def zip_members(data: bytes) -> list[tuple[str, bytes]]:
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        return [(n, z.read(n)) for n in z.namelist()]


def main() -> int:
    problems: list[str] = []

    # Everything generated except the zips: plain git diff against the commit.
    changed = git("diff", "--name-only", "HEAD", "--", "dist/", "plugin/").decode().split()
    untracked = git("ls-files", "--others", "--exclude-standard", "--", "dist/", "plugin/").decode().split()
    for path in changed + untracked:
        if path not in ZIPS:
            problems.append(f"{path} differs from a fresh build")

    for path in ZIPS:
        try:
            committed = git("show", f"HEAD:{path}")
        except subprocess.CalledProcessError:
            problems.append(f"{path} is not committed")
            continue
        built = (ROOT / path).read_bytes()
        a, b = zip_members(committed), zip_members(built)
        if [n for n, _ in a] != [n for n, _ in b]:
            problems.append(f"{path}: member list differs from a fresh build")
        else:
            for (name, x), (_, y) in zip(a, b):
                if x != y:
                    problems.append(f"{path}: {name} differs from a fresh build")

    if problems:
        for p in problems:
            print(f"  FAIL {p}")
        print("Generated files are out of date. Run 'python scripts/build.py' and commit the result.")
        return 1
    print("  ok   dist/ and plugin/ match a fresh build (zips compared by contents)")
    # Leave the working tree as committed, so later steps see the checked-in artifacts.
    git("checkout", "--", *ZIPS)
    return 0


if __name__ == "__main__":
    sys.exit(main())
