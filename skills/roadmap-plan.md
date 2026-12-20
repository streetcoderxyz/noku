---
name: roadmap-plan
description: Shape raw ideas into PRD-ready briefs. Score backlog with RICE or MoSCoW.
domain: pm
phase: plan
---

Before `/plan` spawns a feature slug:

1. If user input is a raw idea (no clear scope), expand into a brief: problem, target user, hypothesis, success metric.
2. If multiple items provided, score each:
   - **RICE**: Reach × Impact × Confidence ÷ Effort
   - **MoSCoW**: Must · Should · Could · Won't
3. Write scored list to `.noku/backlog.md`. Sort descending.
4. Enforce one-feature-at-a-time: if `.noku/active` is set, refuse new `/plan` with `✗ active feature exists: {slug}. Ship or cancel first.`

Pick the top-ranked item; pass its brief to prd-gen.
