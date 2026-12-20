#!/usr/bin/env python3
"""FTS5 search index over past .noku features (archived + in-flight).

Usage:
  knowledge_index.py build              # (re)build index if content changed
  knowledge_index.py query "<terms>"    # build-if-stale, then print top 5

Never blocks /plan:
  - Set NOKU_INDEX_DISABLE=1 to opt out entirely.
  - If the linked sqlite3 build lacks FTS5, exits 0 with a notice.
"""
from __future__ import annotations

import hashlib
import os
import sqlite3
import sys
from pathlib import Path

DB = Path(".noku/index.db")
FILES = ("idea.md", "prd.md", "tasks.md", "log.md")


def skip(reason: str) -> None:
    print(f"ℹ knowledge-index: {reason} — skipping", file=sys.stderr)
    sys.exit(0)


def feature_dirs() -> list[tuple[Path, str]]:
    """Return [(dir, status), ...] sorted by path, status in {archived, active}."""
    out: list[tuple[Path, str]] = []
    for parent, status in ((Path(".noku/archived"), "archived"),
                           (Path(".noku/features"), "active")):
        if parent.is_dir():
            out.extend((d, status) for d in sorted(parent.iterdir()) if d.is_dir())
    return out


def fingerprint(dirs: list[tuple[Path, str]]) -> str:
    h = hashlib.sha1()
    for d, _ in dirs:
        for name in FILES:
            f = d / name
            if f.is_file():
                h.update(str(f).encode("utf-8"))
                h.update(b"\0")
                h.update(f.read_bytes())
                h.update(b"\0")
    return h.hexdigest()


def body_of(d: Path) -> str:
    parts = []
    for name in FILES:
        f = d / name
        if f.is_file():
            parts.append(f.read_text(encoding="utf-8", errors="replace"))
    return "\n".join(parts)


def connect() -> sqlite3.Connection:
    DB.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB)
    try:
        conn.execute("CREATE VIRTUAL TABLE temp.t USING fts5(x)")
    except sqlite3.OperationalError:
        conn.close()
        skip("sqlite3 lacks FTS5")
    return conn


def rebuild(conn: sqlite3.Connection, dirs: list[tuple[Path, str]]) -> None:
    with conn:
        conn.execute("DROP TABLE IF EXISTS features")
        conn.execute(
            "CREATE VIRTUAL TABLE features USING fts5(slug, status UNINDEXED, body)"
        )
        conn.execute("CREATE TABLE IF NOT EXISTS meta(key TEXT PRIMARY KEY, value TEXT)")
        conn.executemany(
            "INSERT INTO features(slug, status, body) VALUES (?, ?, ?)",
            [(d.name, status, body_of(d)) for d, status in dirs],
        )
        conn.execute(
            "INSERT OR REPLACE INTO meta(key, value) VALUES ('fingerprint', ?)",
            (fingerprint(dirs),),
        )
    print(f"✓ knowledge-index: rebuilt ({len(dirs)} features)", file=sys.stderr)


def ensure(conn: sqlite3.Connection) -> list[tuple[Path, str]]:
    dirs = feature_dirs()
    cur = fingerprint(dirs)
    try:
        row = conn.execute(
            "SELECT value FROM meta WHERE key='fingerprint'"
        ).fetchone()
    except sqlite3.OperationalError:
        row = None
    if row and row[0] == cur:
        print(f"✓ knowledge-index: up to date ({len(dirs)} features)", file=sys.stderr)
        return dirs
    rebuild(conn, dirs)
    return dirs


def build_match(terms: str) -> str:
    """Turn free text into a safe FTS5 MATCH expression: each token a quoted
    phrase, ANDed implicitly. Drops embedded double quotes to keep syntax valid.
    """
    return " ".join(f'"{tok}"' for tok in terms.replace('"', "").split() if tok)


def query(conn: sqlite3.Connection, terms: str) -> None:
    ensure(conn)
    match = build_match(terms)
    if not match:
        print("ℹ knowledge-index: empty query", file=sys.stderr)
        return
    rows = conn.execute(
        """
        SELECT '[' || status || '] ' || slug || '  '
               || snippet(features, 2, '«', '»', '…', 8)
        FROM features WHERE features MATCH ? ORDER BY rank LIMIT 5
        """,
        (match,),
    ).fetchall()
    for (line,) in rows:
        print(line)


def main(argv: list[str]) -> int:
    if os.environ.get("NOKU_INDEX_DISABLE") == "1":
        skip("disabled via NOKU_INDEX_DISABLE")

    cmd = argv[1] if len(argv) > 1 else "query"
    if cmd == "build":
        with connect() as conn:
            ensure(conn)
    elif cmd == "query":
        terms = argv[2] if len(argv) > 2 else ""
        with connect() as conn:
            query(conn, terms)
    else:
        print("usage: knowledge_index.py {build|query <terms>}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
