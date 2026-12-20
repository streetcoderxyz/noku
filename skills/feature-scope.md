---
name: feature-scope
description: Cut PRD scope to MVP. Split oversized features.
domain: pm
phase: plan
---

After prd.md is generated, inspect:

- Acceptance criteria count. If > 5: `⚠ scope risk: {n} criteria — split feature`.
- Surfaces touched (API routes, UI pages, services). If > 3: `⚠ cross-cutting — split feature`.
- Task count in tasks.md. If > 7: `⚠ scope risk: {n} tasks — split feature, not the file`.
- "Nice-to-have" language in How section → flag as gold-plating.

If split required:

1. Propose 2–3 sequenced slugs, each with ≤5 criteria.
2. Write proposal to `.noku/features/{slug}/split-proposal.md`.
3. Halt /plan until user confirms split or overrides.

No split needed → pass silently.
