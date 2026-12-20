---
name: auto-checkpoint
description: Priority-tiered context.md snapshots. Cap at 100 lines.
phase: build
---

Tag every write into context.md with a priority tier:

- **P1 critical** — Session fields (current_task, branch, last_commit, next). Always preserved.
- **P2 high** — Blockers, Decisions links. Preserved under normal pressure.
- **P3 normal** — Gotchas, log references. Dropped when context tight.
- **P4 low** — token stats, session intent. Dropped first.

Budget: 100 lines total. When over budget, drop lowest tier first. Preserve vault section headers (Purpose / Session / Decisions / Blockers / Gotchas); tier maps into those sections.

Run before each commit during /build.
