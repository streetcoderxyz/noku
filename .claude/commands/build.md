Read .noku/active. Read context.md if exists (resume). Then read tasks.md. Load phase: build skills.

Pick next unchecked task whose deps are all checked.

For that task:
1. Write failing test first.
2. Implement until test passes.
3. Run full test suite. Fix if broken.
4. Mark task [x] in tasks.md.
5. Append one-line summary to log.md.
6. Update context.md: current_task, last_commit, decisions, next task.
7. Commit: feat: {task description} [TASK-N]

If no ready tasks, report status and stop.

Loop: after commit, pick next ready task. Stop after 5 tasks or when blocked.
