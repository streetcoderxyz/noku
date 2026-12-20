---
name: sandbox-output
description: Redirect raw test/lint output to log.md. Surface summary only.
phase: build
---

When running test or lint commands during /build:

1. Redirect full stdout+stderr to `.noku/features/{slug}/log.md` under a timestamped section.
2. Parse output for counts: pass, fail, warn, error.
3. Surface only a one-line summary to context: `✓ 12 pass · ✗ 1 fail · ⚠ 2 warn`.
4. On failure, extract only the first failing assertion + file:line. Full trace stays in log.md.

Never let raw test output enter context. If parser cannot detect counts, emit `⚠ output in log.md ({n} lines)`.
