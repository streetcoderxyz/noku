---
name: review-security
description: Scan for security issues before ship.
domain: eng
phase: ship
---

Scan changed files since last tag/merge:

1. **Secrets:** grep for API keys, tokens, passwords. Check .env not in .gitignore.
2. **Injection:** find unsanitized input in SQL, shell commands, HTML.
3. **Resources:** unclosed file handles, DB connections.

Severity:
- **critical:** hardcoded secrets, injection. Block ship.
- **warn:** missing validation, unclosed handles.
- **info:** minor style issues.

Block /ship on any critical finding.
