![Noku](assets/noku.png)

# Noku

Lightweight dev workflow for solo builders.

## Why

Heavy project management tools add ceremony you don't need when you're building alone. Noku gives you three commands, pluggable skills, and ~500 tokens per run. No dependencies beyond bash.

## Quick start

```bash
# Add to your project
git clone https://github.com/your-username/noku.git .noku-plugin

# Plan a feature
/plan add user authentication with JWT

# Build it (TDD, one task at a time)
/build

# Ship it (review, merge, deploy)
/ship
```

## Architecture

```
/plan ──→ /build ──→ /ship
  │         │          │
  ▼         ▼          ▼
plan       build      ship
skills     skills     skills
  │         │          │
  ▼         ▼          ▼
.noku/features/{slug}/
├── prd.md       ← feature spec
├── tasks.md     ← task list
├── log.md       ← decisions
└── context.md   ← session memory
```

Each command loads only skills matching its phase and your project's domain.

## Skill system

Skills are single `.md` files in `.claude/skills/`. Each declares:

```yaml
---
name: skill-name
domain: eng          # optional: eng | marketing | design
phase: build         # required: plan | build | ship
---
```

- **Phase filtering:** `/build` only loads `phase: build` skills.
- **Domain filtering:** If `noku.yaml` says `domain: eng`, only `domain: eng` and domain-less skills load.
- **Token budget:** Each skill <100 tokens. Total per run <600 tokens.

### Built-in skill packs

| Skill | Domain | Phase | What it does |
|-------|--------|-------|-------------|
| prd-gen | eng | plan | Expand one-liner into structured PRD |
| lint-go | eng | build | Run golangci-lint after file writes |
| review-security | eng | ship | Scan for secrets, injection, leaks |
| deploy-vercel | eng | ship | Deploy to Vercel production |
| campaign-plan | marketing | plan | Structure campaign with channels/timeline |
| content-write | marketing | build | Write content with hooks and metadata |
| content-review | marketing | ship | Review CTAs, voice, links |
| design-brief | design | plan | Structure design request into brief |
| design-create | design | build | Generate SVG/HTML/React deliverables |
| design-review | design | ship | Verify contrast, dimensions, formats |
| knowledge-index | *all* | plan | Search past features via SQLite FTS5 |

## Configuration

```yaml
# noku.yaml
project: my-app        # project name
domain: eng             # eng | marketing | design

skills:
  exclude: []           # skill names to skip

git:
  auto_commit: true     # commit after each task
  tag: false            # tag on ship

deploy:
  enabled: false        # run deploy skill on ship
```

## Token budget

| Component | Words | ~Tokens |
|-----------|-------|---------|
| CLAUDE.md | ~210 | ~275 |
| Command (each) | ~90 | ~120 |
| Skill (each) | ~70 | ~90 |
| **Typical /build run** | **~440** | **~575** |

Typical run = CLAUDE.md + 1 command + 2 skills.

## License

MIT
