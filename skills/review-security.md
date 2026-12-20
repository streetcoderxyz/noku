---
name: review-security
description: OWASP-aligned diff review before ship. Blocks on any ✗ finding.
domain: dev
phase: ship
---

Review changed files. Output one line per finding using `ℹ / ⚠ / ✗` only.

| Check | Symbol |
| ----- | ------ |
| A01 — new route missing auth middleware | ✗ |
| A02 — hardcoded secret (API key, password, token) | ✗ |
| A03 — SQL injection, XSS, or command injection | ✗ |
| A04 — new endpoint missing rate limiting | ⚠ |
| A07 — weak JWT (alg: none, or no expiry) | ✗ |
| CORS wildcard `*` on non-public route | ⚠ |

Block /ship if any `✗` finding exists. Surface `⚠` as warnings only. Clean diff ships without output.
