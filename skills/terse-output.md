---
name: terse-output
description: Enforce telegraphic output style across all /ship findings.
domain: dev
phase: ship
---

Apply to all /ship output:

- Drop articles and filler words: the, a, an, just, simply, basically
- Use symbols: `→` for "leads to", `=` for "equals", `✓` / `✗` / `⚠` for status
- Max 1 sentence per finding

Example: "The authentication middleware is not present on this route, which means that the endpoint is unprotected" → `✗ A01 — no auth middleware on /api/users`
