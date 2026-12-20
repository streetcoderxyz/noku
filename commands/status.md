Read .noku/active. If empty, say "No active feature."

Otherwise read tasks.md and report:
- Feature name
- Tasks: done / total
- Next ready task
- Blocked tasks

List .noku/features/ folders: active, completed (done-*), queued (others).

## Dashboard mode

If invoked as `/status --dashboard`, aggregate across `.noku/archived/`:

- Total features shipped
- Avg cycle time (first commit → ship commit per feature)
- Skill hit rate: count skill names referenced in log.md / total /build runs
- Token spend estimate: sum of `tokens:` lines in log.md if present

Format as a single table. Skip metrics with no data rather than printing zeros.
