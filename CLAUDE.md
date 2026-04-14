# Noku

Three commands: /plan, /build, /ship.

## Store

`.noku/active` — current slug.
`.noku/features/{slug}/` — prd.md, tasks.md, log.md, context.md.

/plan creates dir + sets active. /build works tasks + updates context.md. /ship archives as done-{slug}.

## context.md

State: current_task, branch, last_commit. Decisions. Blockers. Next.

## Rules

- Read tasks.md first. One task at a time. Commit after each.
- Commit: `type: description [TASK-N]`
- Run tests before commit. No failing tests.
- No changes outside task scope.

## Skills

Load .claude/skills/ matching current phase + domain from noku.yaml. No domain = always loads. Skip noku.yaml → skills.exclude.
