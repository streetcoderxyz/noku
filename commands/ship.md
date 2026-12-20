Read `.noku/active`. If empty, abort: "No active feature." Load phase: ship skills.

1. Security review — scan diff since last ship for:
   - OWASP A01–A07: auth bypass, hardcoded secrets, injection (SQL/XSS/cmd), weak JWT
   - Hardcoded secrets: API keys, tokens, passwords
   - CORS wildcards (`Access-Control-Allow-Origin: *`)

2. Flag each finding by severity:
   - ✗ critical — blocks ship
   - ⚠ warn — proceed, record in log.md
   - ℹ info — log only

3. If any ✗: abort. Report findings. User fixes and retries.

4. Write `.noku/features/{slug}/ship-checklist.md` (from vault ship template):
   Frontmatter: title, prd, shipped_at, shipped_by.
   Sections: **What Shipped** · **Migration** · **Feature Flags / Config** · **API Changes** · **Rollback Plan** · **Smoke Test** · **Acceptance Criteria Verified** (copy Done When from prd.md) · **Known Limitations** · **References**.

5. `mv .noku/features/{slug}/ .noku/archived/{slug}/`. Clear `.noku/active`.

6. Post-ship analysis — if `prompt-learner` skill loaded, follow it now against `.noku/archived/{slug}/`. Skip silently if skill not loaded or no `log.md`.

7. Report: tasks completed, files changed, findings summary.
