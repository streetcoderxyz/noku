---
name: infra-plan
description: Map PRD to infra requirements. Flag missing provisioning tasks.
domain: devops
phase: plan
---

After prd.md is generated, scan How + Context for infra signals:

- Compute (new service, worker, cron)
- Storage (DB table, bucket, cache)
- Network (DNS, subdomain, CDN)
- Secrets (API keys, tokens, certs)
- Env vars (new config keys)

For each signal, ensure a matching task exists in tasks.md. Missing → append:

```
TASK-N: provision {resource} [complexity: standard] [depends: ]
```

Flag `⚠ infra gap: {resource}` if /plan finishes without provisioning tasks.
