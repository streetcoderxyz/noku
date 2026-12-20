---
name: deploy-monitor
description: Post-deploy health checks and rollback triggers.
domain: devops
phase: ship
---

After deploy skill runs, before archive:

1. Run smoke checks: HTTP 200 on health endpoint, 3 critical routes. Timeout 60s total.
2. If any check fails, trigger rollback (redeploy previous tag or revert commit) and block archive: `✗ deploy failed: {route} {status}`.
3. On success, wire observability if missing: structured log format check, uptime probe registered.
4. Append results to log.md: timestamp, status, latency per probe.

Skip silently if `deploy.enabled: false`.
