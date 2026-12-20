---
name: test-plan
description: Map PRD acceptance criteria to test scenarios.
domain: qa
phase: plan
---

After prd.md is generated, append a `## Tests` section to tasks.md:

- Happy path per acceptance criterion.
- Edge cases: empty input, max input, boundary values.
- Negative cases: invalid input, auth failure, network error.

Enforce: every acceptance criterion has ≥1 test scenario. Flag missing as `⚠ no test scenario for: {criterion}`.

Do not block /plan.
