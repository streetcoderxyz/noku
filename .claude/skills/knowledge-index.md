---
name: knowledge-index
description: Search past project features via FTS index.
phase: plan
---

When user says "search past projects":

1. Check `sqlite3` available. If not, skip silently. Never block /plan.
2. If `.noku/index.db` missing, create FTS5 table and index all `.noku/features/` dirs.
3. Query: `SELECT slug, rank FROM features WHERE features MATCH ? ORDER BY rank LIMIT 5;`
4. Return top 5 with slug and snippet.
5. Rebuild only when new features found since last build.
