#!/usr/bin/env python3
"""Tests for knowledge-index: FTS5 build, query, watermark rebuild, skip-clean."""
from __future__ import annotations

import os
import sqlite3
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "knowledge_index.py"

passes = 0
fails = 0


def ok(msg: str) -> None:
    global passes
    print(f"PASS: {msg}")
    passes += 1


def bad(msg: str) -> None:
    global fails
    print(f"FAIL: {msg}")
    fails += 1


def check(cond: bool, win: str, lose: str) -> None:
    ok(win) if cond else bad(lose)


# Skip suite cleanly if the host's sqlite3 lacks FTS5 — the script is designed
# to no-op in that case, so there's nothing to assert.
try:
    sqlite3.connect(":memory:").execute("CREATE VIRTUAL TABLE t USING fts5(x)")
except sqlite3.OperationalError:
    print("SKIP: sqlite3 with FTS5 not available on host")
    sys.exit(0)

if not SCRIPT.is_file():
    bad("scripts/knowledge_index.py missing")
    print(f"\nResults: {passes} passed, {fails} failed")
    sys.exit(1)


def run(project: Path, *args: str, env_extra: dict[str, str] | None = None) -> tuple[int, str, str]:
    env = os.environ.copy()
    if env_extra:
        env.update(env_extra)
    proc = subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        cwd=project, env=env, capture_output=True, text=True,
    )
    return proc.returncode, proc.stdout, proc.stderr


def mk_feature(dir_: Path, idea: str, prd: str, tasks: str, log: str) -> None:
    dir_.mkdir(parents=True, exist_ok=True)
    (dir_ / "idea.md").write_text(idea + "\n", encoding="utf-8")
    (dir_ / "prd.md").write_text(prd + "\n", encoding="utf-8")
    (dir_ / "tasks.md").write_text(tasks + "\n", encoding="utf-8")
    (dir_ / "log.md").write_text(log + "\n", encoding="utf-8")


with tempfile.TemporaryDirectory() as tmp:
    project = Path(tmp)
    mk_feature(
        project / ".noku/archived/202401010900-oauth-login",
        "OAuth login idea",
        "Add OAuth authentication with JWT refresh token rotation",
        "TASK-1 wire OAuth provider",
        "shipped OAuth login",
    )
    mk_feature(
        project / ".noku/archived/202402020900-csv-export",
        "CSV export idea",
        "Stream large report downloads as CSV without buffering",
        "TASK-1 add CSV streaming endpoint",
        "shipped CSV export",
    )

    # 1. query builds the index and matches the right feature by keyword
    _, out, _ = run(project, "query", "oauth")
    check("202401010900-oauth-login" in out,
          "query 'oauth' returns oauth feature",
          f"query 'oauth' should return oauth-login (got: {out!r})")
    check("202402020900-csv-export" not in out,
          "query 'oauth' excludes unrelated csv feature",
          f"query 'oauth' should NOT return csv-export (got: {out!r})")

    # 2. index db artifact created
    check((project / ".noku/index.db").is_file(),
          "index.db created under .noku/",
          "index.db not created")

    # 3. body content (not just slug) is searchable via FTS5
    _, out, _ = run(project, "query", "authentication")
    check("202401010900-oauth-login" in out,
          "query 'authentication' matches prd body",
          f"query 'authentication' should match oauth prd body (got: {out!r})")

    _, out, _ = run(project, "query", "streaming")
    check("202402020900-csv-export" in out,
          "query 'streaming' matches csv feature",
          f"query 'streaming' should match csv feature (got: {out!r})")

    # 4. watermark: unchanged data must NOT trigger a rebuild
    _, _, err = run(project, "build")
    check("up to date" in err.lower(),
          "second build skips rebuild (up to date)",
          f"second build should report up-to-date (got: {err!r})")

    # 5. new feature appears -> rebuild + becomes searchable
    mk_feature(
        project / ".noku/archived/202403030900-webhooks",
        "Webhooks idea",
        "Deliver outbound webhooks with retry and signing",
        "TASK-1 webhook dispatcher",
        "shipped webhooks",
    )
    _, _, err = run(project, "build")
    check("up to date" not in err.lower(),
          "build after new feature triggers rebuild",
          f"build after new feature should rebuild, not report up-to-date (got: {err!r})")
    _, out, _ = run(project, "query", "webhooks")
    check("202403030900-webhooks" in out,
          "new feature searchable after rebuild",
          f"new feature should be searchable (got: {out!r})")

    # 6. skip-clean: disable hook must exit 0 and never block
    code, _, err = run(project, "query", "oauth", env_extra={"NOKU_INDEX_DISABLE": "1"})
    check(code == 0,
          "NOKU_INDEX_DISABLE exits 0 (non-blocking)",
          f"NOKU_INDEX_DISABLE should exit 0 (got code {code})")
    check("skip" in err.lower(),
          "NOKU_INDEX_DISABLE emits skip notice",
          f"NOKU_INDEX_DISABLE should emit a skip notice (got: {err!r})")

print()
print(f"Results: {passes} passed, {fails} failed")
sys.exit(0 if fails == 0 else 1)
