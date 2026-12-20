# Skill Authoring Guide

Skills are markdown files with frontmatter. Loaded by phase + domain.

## Frontmatter

```yaml
---
name: skill-name
description: one-line purpose
domain: dev           # optional — core: dev | qa · extra: pm | devops | marketing | design
phase: plan           # required: plan | build | ship (comma-separated for multi-phase)
---
```

No `domain:` → loads for all domains.

## Six patterns

1. **Linter** — scan input, flag violations, never block. Example: `prd-gen`, `feature-scope`.
2. **Reviewer** — inspect artifact, emit ✗/⚠/ℹ findings. Block on ✗ only. Example: `review-security`, `test-review`.
3. **Generator** — produce new files from a template. Example: `content-write`, `ci-setup`.
4. **Shortcut** — detect a prefix/pattern, skip ceremony. Example: `hotfix`.
5. **Post-action** — run after a command completes. Example: `obsidian-sync`, `prompt-learner`.
6. **Conditional** — activate only when specific config or input matches. Example: `deploy-vercel`, `deploy-monitor`.

## Budget

- Each skill < 300 tokens (word count × 1.3).
- Prefer imperative voice. No hedging.
- Reference files by relative path. Never hardcode user paths.

## Testing

Drop into `.claude/skills/`, run the matching command, verify only the expected skill activates. Use `tests/test_skill_loader.py` for loader regressions.
