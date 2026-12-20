# Noku Skill Format

One `.md` file per skill. Frontmatter + imperative instructions.

## Contract

- **Frontmatter required:** name, phase (plan|build|ship)
- **Frontmatter optional:** domain — core: dev|qa · extra: pm|devops|marketing|design
- **Body:** imperative instructions, <50 lines, ~300 tokens max
- **No domain** = cross-cutting skill, loads for all domains in its phase
- **Excluded** via `noku.json → skills.exclude[]`

## Frontmatter

```yaml
---
name: skill-name
description: One line.
domain: dev          # optional — core: dev | qa · extra: pm | devops | marketing | design
phase: build         # required: plan | build | ship
---
```

## Loading rules

1. Match phase to current command (plan/build/ship).
2. Match domain to `noku.json → domain` (if skill declares one).
3. Skills with no domain always load for their phase.
4. Skills in `skills.exclude` never load.

## Examples

**Engineering skill (phase: build):**
```yaml
---
name: lint-go
description: Run golangci-lint after file writes.
domain: dev
phase: build
---
```

**Cross-cutting skill (no domain):**
```yaml
---
name: knowledge-index
description: Search past project features.
phase: plan
---
```
