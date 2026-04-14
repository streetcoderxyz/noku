Read .noku/active. Load phase: ship skills.

1. Review: read diff since last tag/merge. Check:
   - Unused imports, dead code
   - Missing error handling
   - Tests covering new code
   - Security: hardcoded secrets, SQL injection, XSS
   Flag severity (critical/warn/info). Auto-fix critical.

2. Merge: if on feature branch, merge to main. Tag if noku.yaml → tag: true.

3. Deploy: run deploy skill if present. Skip if none.

4. Archive: rename .noku/features/{slug} to done-{slug}. Clear .noku/active.

Report: tasks completed, files changed, issues found/fixed.
