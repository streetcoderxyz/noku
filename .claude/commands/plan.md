Read user's feature description. Load phase: plan skills.

1. Slugify feature name (lowercase, hyphens).
2. Create .noku/features/{slug}/.
3. Write prd.md: if one-liner, expand with Problem/Solution/Out-of-scope (2-3 lines each).
4. Decompose into tasks in tasks.md:
   - [ ] TASK-N: description (depends: TASK-X, TASK-Y)
5. Create log.md with header: # {Feature} — Log
6. Create context.md with initial state: current_task=TASK-1, no decisions, no blockers.
7. Write slug to .noku/active.
8. Commit: plan: {feature name}

One task = one commit. If a task touches 5+ files, split it.
