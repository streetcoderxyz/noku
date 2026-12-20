---
name: test-write
description: Generate unit/integration/e2e tests from tasks.
domain: qa
phase: build
---

For each task with a `test:` hint or any task when `domain: qa`:

1. Detect project test framework (package.json, go.mod, pytest.ini, etc.).
2. Write one test file per task following existing test conventions.
3. Test-first: write failing test, run, confirm fail, then implement.
4. Fixtures colocated with tests. No shared mutable state.

Commit test + impl together: `test: {desc} [TASK-N]`.
