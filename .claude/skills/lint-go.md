---
name: lint-go
description: Run golangci-lint after file writes.
domain: eng
phase: build
---

After writing any .go file:

1. Run `golangci-lint run ./...` on changed packages.
2. If linter not installed, skip silently.
3. Auto-fix fixable issues: `golangci-lint run --fix ./...`.
4. Report unfixable issues inline. Do not commit until resolved.

Suppress noisy linters (depguard, gochecknoglobals) unless project .golangci.yml exists.
