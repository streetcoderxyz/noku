---
name: prompt-learner
description: Post-ship cycle analysis. Suggest skill/prompt improvements.
phase: ship
---

After `/ship` archives a feature:

1. Dispatch a Haiku sub-agent to read `.noku/archived/{slug}/log.md` and `context.md`.
2. Extract: cycle time, task count, retries, repeated blockers, skill hit rate.
3. Write `.noku/archived/{slug}/learnings.md`:
   - Cycle stats (tasks, retries, avg time/task)
   - Repeated patterns (3+ occurrences)
   - Suggested skill edits (file + proposed change)
   - Suggested prompt rewrites
4. Never auto-apply. Human reviews and merges.

Skip silently if no log.md. Never block /ship.
