---
name: ci-setup
description: Generate or patch GitHub Actions workflow.
domain: devops
phase: build
---

When a task mentions CI, lint gate, or test matrix:

1. Detect stack (package.json, go.mod, pyproject.toml).
2. If `.github/workflows/` missing, generate `ci.yml`: checkout, setup language, cache deps, install, lint, test, upload artifacts.
3. If present, patch existing workflow — never overwrite. Add missing steps (cache, lint, test matrix). Preserve user-defined jobs.
4. Matrix covers current LTS + latest for the detected language.

Commit: `ci: {action} workflow [TASK-N]`.
