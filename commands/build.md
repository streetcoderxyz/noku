Read .noku/active. Read context.md if exists (resume). Then read tasks.md. Load phase: build skills.

Pick next unchecked task whose deps are all checked.

Model router: read noku.json → model.router. force-haiku|force-sonnet|force-opus overrides all tasks. Otherwise: [complexity: light]→Haiku sub-agent · standard→Sonnet · complex→Opus.

For that task, record the chosen model `{M}` (`haiku` | `sonnet` | `opus`):

1. Write failing test first.
2. Implement until test passes.
3. Run full test suite. Fix if broken.
4. Mark task `[x]` in tasks.md.
5. Append to log.md: `TASK-N · {M} · {one-line summary}`.
6. Update context.md: current_task, branch, last_commit, decisions, blockers, next. Append touched files to **Files** as `path:Lstart-Lend — role` (≤6 total, evict least-recent). Skip dirs, deleted files, and files already listed within ±10 lines.
7. Commit `{type}: description [TASK-N]` with trailer line `model: {M}`. type = feat | fix | docs | test | chore | refactor.

Cross-repo audit: `git log --grep="^model: opus"`. Per-feature audit: read `log.md`.

Stop conditions:

- No ready tasks → report and stop.
- 5 tasks completed → stop.
- Blocked (unmet deps, or test fails 2 retries) → record in context.md blockers, stop.
