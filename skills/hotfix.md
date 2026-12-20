---
name: hotfix
description: Fast-path planning for fix/bug/hotfix prefixed features.
domain: dev
phase: plan
---

If feature name starts with `fix:`, `bug:`, or `hotfix:`:

1. Skip PRD generation entirely.
2. Create one task in tasks.md tagged `[complexity: light]`.
3. If the description references 3 or more distinct files, escalate to `[complexity: standard]`.
4. Task body MUST require root-cause identification before any code change. Hotfix shortcuts ceremony, not investigation. Defer to `debug` skill (or `systematic-debugging` if present) during /build.

Otherwise continue normal /plan flow.
