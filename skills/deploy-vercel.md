---
name: deploy-vercel
description: Deploy to Vercel production.
domain: dev
phase: ship
---

1. Verify `vercel` CLI installed. If not, report and skip.
2. Run `vercel --prod --yes`.
3. Capture deployment URL from output.
4. If deploy fails, print error. Do not retry.
5. Append deployment URL and timestamp to log.md.
