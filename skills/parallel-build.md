---
name: parallel-build
description: Dispatch independent ready tasks as parallel sub-agents, max 3 concurrent.
domain: dev
phase: build
---

Before starting tasks, inspect the ready list (deps met, not done):

- If 2+ ready tasks touch no shared files: dispatch as parallel sub-agents (max 3).
- If any two ready tasks share a file: run those sequentially; parallelize the rest.

After all sub-agents complete: merge results, update context.md, commit in task order.
