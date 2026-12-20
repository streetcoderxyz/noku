---
name: knowledge-index
description: Search past project features via a SQLite FTS5 index.
phase: plan
---

Triggers when the user says "search past projects" (or similar) during /plan.

1. Run `scripts/knowledge_index.py query "<user terms>"`.
2. Relay the printed rows verbatim: `[status] slug  «snippet»`, top 5 by relevance.
3. If output is empty, say so in one line. Never block /plan.

The script is the only mechanism — do not hand-roll SQL. It:

- Skips silently (exit 0) when `NOKU_INDEX_DISABLE=1` or the linked `sqlite3` lacks FTS5.
- Indexes `idea.md`, `prd.md`, `tasks.md`, `log.md` across both `.noku/archived/*` (shipped) and `.noku/features/*` (in-flight) into `.noku/index.db`.
- Schema: `CREATE VIRTUAL TABLE features USING fts5(slug, status UNINDEXED, body)`.
- Query: `... WHERE features MATCH ? ORDER BY rank LIMIT 5`.
- Rebuilds only when content changed (a content fingerprint in a `meta` table is the watermark); otherwise reports "up to date" and reuses the index.

Add `.noku/index.db` to the project's `.gitignore` — it is a rebuildable artifact.
