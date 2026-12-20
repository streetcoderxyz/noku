#!/usr/bin/env python3
"""One-way export from .noku/features/{slug}/ to an Obsidian vault.

Usage: sync_obsidian.py <slug> <vault_path>
"""
from __future__ import annotations

import shutil
import sys
from pathlib import Path

MAPPING = [
    ("idea.md", "01-ideas"),
    ("prd.md", "02-prds"),
    ("tasks.md", "03-tasks"),
    ("release-notes.md", "04-ship"),
]


def main(argv: list[str]) -> int:
    if len(argv) < 3:
        print("usage: sync_obsidian.py <slug> <vault_path>", file=sys.stderr)
        return 2
    slug, vault = argv[1], Path(argv[2])

    src = Path(".noku/features") / slug
    if not src.is_dir():
        src = Path(".noku/archived") / slug
    if not src.is_dir():
        print(f"⚠ obsidian-sync: no feature dir for {slug}", file=sys.stderr)
        return 0
    if not vault.is_dir():
        print(f"⚠ obsidian-sync: vault not found: {vault}", file=sys.stderr)
        return 0

    for _, sub in MAPPING:
        (vault / sub).mkdir(parents=True, exist_ok=True)
    for filename, sub in MAPPING:
        f = src / filename
        if f.is_file():
            shutil.copy(f, vault / sub / f"{slug}.md")

    print(f"✓ obsidian-sync: {slug} → {vault}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
