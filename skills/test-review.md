---
name: test-review
description: Verify coverage, flag untested branches, report flakiness.
domain: qa
phase: ship
---

Before archive:

1. Run full test suite. Block ship if any fail: `✗ {n} tests failing`.
2. Run coverage report. Flag < 80% line coverage on changed files: `⚠ coverage {pct}% on {file}`.
3. Scan for untested branches (if/else, try/catch without matching test): `⚠ untested branch: {file}:{line}`.
4. Check fixtures: no hardcoded secrets, no shared mutable state.
5. Output `qa-report.md` alongside archived feature: pass/fail counts, coverage, flakiness notes.

Block ship on ✗ only.
