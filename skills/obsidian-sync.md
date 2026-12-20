---
name: obsidian-sync
description: One-way export from .noku/features/{slug}/ to an Obsidian vault.
phase: [plan, ship]
---

Runs after `/plan` creates a feature and after `/ship` archives one.

1. Read `noku.json → obsidian`. If missing, `enabled: false`, or `vault_path` empty, skip silently.
2. Run `scripts/sync_obsidian.py <slug> <vault_path>`.
3. Mapping:
   - `idea.md` → `{vault}/01-ideas/{slug}.md`
   - `prd.md` → `{vault}/02-prds/{slug}.md`
   - `tasks.md` → `{vault}/03-tasks/{slug}.md`
   - ship summary → `{vault}/04-ship/{slug}.md`
4. One-way only. Noku stays source of truth during active execution.
5. On failure, emit `⚠ obsidian-sync failed: {reason}`. Never block /plan or /ship.
