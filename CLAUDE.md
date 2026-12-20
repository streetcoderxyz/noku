# Noku

Minimize token costs while maintaining maximum effectiveness.

Three commands: /plan, /build, /ship.

## Store

- `.noku/active` — current slug (plain text, empty when idle)
- `.noku/features/{slug}/` — idea.md, prd.md, tasks.md, log.md, context.md
- `.noku/archived/{slug}/` — same structure, moved here by /ship

Slug format: `YYYYMMDDHHmm-lowercase-with-hyphens` (datetime prefix from `date +%Y%m%d-%H%M`).

Lifecycle: /plan creates dirs + sets active → /build updates context.md → /ship moves to archived/.

## context.md

Session memory for resuming /build. Follows vault context template:

- Frontmatter: `title`, `scope: feature`, `updated`
- **Purpose** — one line
- **Session** — `current_task`, `branch`, `last_commit`, `next`
- **Decisions** — links to `decisions/NNN-slug.md` (vault decision template)
- **Blockers** — unmet deps, failing tests, open questions
- **Gotchas** — non-obvious traps

## Rules

- `/plan` runs on latest Opus, highest effort.
- Read tasks.md first. One task at a time. Commit after each.
- Commit format: `type: description [TASK-N]`
- Run tests before commit. No failing tests.
- No changes outside task scope.
- ELI5 bugs/decisions/design: one cause, one effect, no jargon.

## Skills

Skills live in `skills/` as markdown files with frontmatter (`phase:`, `domain:`).

Skill loader — run before each command:

1. Read `noku.json → domain` (string or array).
2. Scan `skills/` for `*.md` files with `phase:` frontmatter. `phase:` may be a value or YAML list `[plan, ship]`.
3. Load if current command is in `phase:` AND (`domain:` intersects project domains OR `domain:` absent).
4. Skip any skill whose slug is in `noku.json → skills.exclude`.
