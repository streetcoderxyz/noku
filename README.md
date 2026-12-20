<p align="center">
  <img src="assets/noku.png" alt="Noku" width="220" />
</p>

<h1 align="center">Noku</h1>

<p align="center">
  <img alt="Claude Code" src="https://img.shields.io/badge/claude%20code-plugin-5b5f66?style=for-the-badge&labelColor=4b4f56&color=7c3aed" />
  <img alt="License MIT" src="https://img.shields.io/badge/license-MIT-0a84c6?style=for-the-badge&labelColor=4b4f56" />
  <img alt="Deps bash" src="https://img.shields.io/badge/deps-bash-84cc16?style=for-the-badge&labelColor=4b4f56" />
</p>

<p align="center">
  Coding workflow for solo builders who ship. Plan, build, ship — one task at a time.
</p>

## What it solves

Most dev tools optimize for teams, meetings, and process overhead.  
Noku optimizes for a solo builder's coding speed:

- Three-phase flow: `/plan` -> `/build` -> `/ship`
- Skills loaded only when relevant
- Small context footprint (~500 tokens/run)
- No dependencies beyond bash

## Quick start

```bash
# Plan
/plan add onboarding flow with social login

# Build (one task at a time)
/build

# Ship (review, merge, deploy)
/ship
```

## Install

Three methods:

```bash
# 1. npx (auto-discovers all skills)
npx skills add streetcoderxyz/noku

# 2. Claude Code plugin marketplace
/plugin install noku@noku

# 3. Manual
git clone https://github.com/streetcoderxyz/noku.git
cp -r noku/skills noku/commands .claude/
cp noku/noku.json.template ./noku.json
```

## Architecture

```mermaid
flowchart LR
    A["/plan"] --> B["/build"]
    B --> C["/ship"]

    A --> A1["plan skills"]
    B --> B1["build skills"]
    C --> C1["ship skills"]

    A1 --> D[".noku/features/{slug}/"]
    B1 --> D
    C1 --> D

    D --> E["prd.md (feature spec)"]
    D --> F["tasks.md (execution list)"]
    D --> G["log.md (decisions)"]
    D --> H["context.md (session memory)"]
```

Each command loads only skills matching phase + domain.

## Skill system

Skills are single `.md` files in `.claude/skills/`. Each declares:

```yaml
---
name: skill-name
domain: dev           # optional — core: dev | qa · extra: pm | devops | marketing | design
phase: build          # required: plan | build | ship
---
```

- Phase filtering: `/build` only loads `phase: build` skills.
- Domain filtering: if `noku.json` has `"domain": ["dev", "qa"]`, it loads `dev` + `qa` + domain-less skills.
- Token budget: each skill <100 tokens; total run target <600 tokens.

## Core skills

Coding is Noku's focus. These load for `dev` / `qa` projects, plus the cross-cutting skills that load everywhere.

| Skill | Domain | Phase | What it does |
|-------|--------|-------|-------------|
| prd-gen | dev | plan | Expand one-liner into structured PRD |
| hotfix | dev | plan | Shortcut flow for fix:/bug: prefixes |
| parallel-build | dev | build | Dispatch independent tasks concurrently |
| prompt-optimize | dev | build | Cache-friendly LLM API prompt patterns |
| review-security | dev | ship | Scan for secrets, injection, leaks |
| deploy-vercel | dev | ship | Deploy to Vercel production |
| terse-output | dev | ship | Telegraphic output formatting |
| test-plan | qa | plan | Acceptance-criteria coverage scenarios |
| test-write | qa | build | Generate unit/integration/e2e tests |
| test-review | qa | ship | Coverage, flakiness, fixture hygiene |
| debug | dev | build | Root-cause investigation for fix tasks |
| prompt-learner | *all* | ship | Post-cycle learnings.md (Haiku) |
| auto-checkpoint | *all* | build | Priority-tiered context.md snapshots |
| sandbox-output | *all* | build | Redirect raw test output to log.md |
| knowledge-index | *all* | plan | Search past features via SQLite FTS5 |
| obsidian-sync | *all* | plan, ship | One-way export to Obsidian vault |

## Extra skills (optional)

Not part of the core coding flow and not actively developed. They cost nothing unless you add their domain to `noku.json`, e.g. `"domain": ["dev", "devops"]`.

| Skill | Domain | Phase | What it does |
|-------|--------|-------|-------------|
| infra-plan | devops | plan | Flag missing provisioning tasks |
| ci-setup | devops | build | Generate/patch GitHub Actions workflow |
| deploy-monitor | devops | ship | Post-deploy health checks + rollback |
| roadmap-plan | pm | plan | RICE/MoSCoW backlog scoring |
| feature-scope | pm | plan | Cut scope to MVP, split oversized features |
| ship-notes | pm | ship | Changelog + release notes + summary |
| design-brief | design | plan | Structure design request into brief |
| design-create | design | build | Generate SVG/HTML/React deliverables |
| design-review | design | ship | Verify contrast, dimensions, formats |
| campaign-plan | marketing | plan | Structure campaign with channels/timeline |
| content-write | marketing | build | Write content with hooks and metadata |
| content-review | marketing | ship | Review CTAs, voice, links |

<details>
<summary>UI/UX checklist (design domain)</summary>

Use before `/ship` on design-heavy features:

- Visual hierarchy is clear (headline, body, CTA priorities).
- Text remains readable at small/mobile sizes.
- Hover, focus, active, disabled states are defined for interactive elements.
- Empty/loading/error states are explicitly covered.
- Color usage is semantic and consistent across components.
- Layout remains stable across target breakpoints.
- Export targets (SVG/PNG/HTML/React) match expected dimensions and naming.

</details>

## Configuration

Drop a `noku.json` at your project root. The suggested default works for most engineering projects:

```json
{
  "project": "my-app",
  "domain": "dev",
  "model": {
    "router": "auto"
  },
  "skills": {
    "exclude": []
  },
  "git": {
    "auto_commit": true,
    "tag": false
  },
  "deploy": {
    "enabled": false
  }
}
```

### Fields

| Field | Values | Default | Purpose |
| --- | --- | --- | --- |
| `project` | string | `my-app` | Project name, used in logs and commits |
| `domain` | string or array. Core: `dev` · `qa`. Extra: `pm` · `devops` · `marketing` · `design` | `["dev"]` | Filters which skills load per phase |
| `model.router` | `auto` · `force-haiku` · `force-sonnet` · `force-opus` | `auto` | Route `/build` tasks by complexity or pin a model. `/plan` always runs on the latest Opus at highest reasoning effort — not configurable. |
| `skills.exclude` | array of skill names | `[]` | Disable specific skills |
| `git.auto_commit` | bool | `true` | Commit after each completed task |
| `git.tag` | bool | `false` | Tag release on `/ship` |
| `deploy.enabled` | bool | `false` | Run the deploy skill during `/ship` |
| `obsidian.enabled` | bool | `false` | Export features to an Obsidian vault |
| `obsidian.vault_path` | string | `""` | Absolute path to the target Obsidian vault |
| `obsidian.mode` | `export` | `export` | One-way export only; no two-way sync |

### Example: local development

A good starting config while you're iterating on a project. Auto-router picks the cheapest model per task, every task auto-commits, no tagging, no deploy.

```json
{
  "project": "my-app",
  "domain": "dev",
  "model": {
    "router": "auto"
  },
  "git": {
    "auto_commit": true,
    "tag": false
  },
  "deploy": {
    "enabled": false
  }
}
```

Flip `git.tag` and `deploy.enabled` to `true` once you're ready to ship to production.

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
