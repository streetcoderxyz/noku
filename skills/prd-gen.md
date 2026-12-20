---
name: prd-gen
description: Generate and validate prd.md against vault prd template. Hard caps on length.
domain: dev
phase: plan
---

Sections required (from `_templates/prd.md`):

- Problem · ≤2 sentences · ≤25 words
- Solution · ≤3 sentences · ≤40 words
- Scope · inline `MUST · …` and `WON'T · …` lines · items joined with ` · ` · ≤5 items each
- Technical Approach · ≤50 words · `Tricky · …` inline line for ≤3 caveats joined with ` · `
- Edge Cases · ≤5 bullets · ≤1 line each
- Done When · ≤5 checklist items · ≤1 line each
- References · ≤5 bullets · no prose annotations · use ` · ` to separate label and pointer
- Build Log · empty at /plan
- Retro · empty at /plan

Frontmatter required: `title`, `slug`, `type`, `status`, `priority`, `created`, `updated`.

Layout rules (cut structural waste so word budget reflects content):

- One blank line between sections. None inside a section.
- No standalone `**MUST Have**` / `**WON'T Do**` / `**Tricky Parts**` sub-headers — collapse into inline `MUST ·` / `WON'T ·` / `Tricky ·` lines.
- Section-budget HTML comments are write-time anchors only. Strip them after the writer is done; they must not appear in the final committed file.

Inline-section template (canonical):

```md
## Scope
MUST · `loadSession()` returns id · `saveSession(id)` writes JSON · `resetSession()` deletes · env-var path override · Vitest tests
WON'T · TTL/expiry · concurrent sessions · encryption · IPC wiring (later)

## Technical Approach
`fs/promises` module at `src/session/manager.ts`. JSON `{ session_id }`. Path from `SESSION_PATH` env or config dir. `ensureDir()` recurses before writes.
Tricky · cross-platform paths via `path.join` · save/reset race acceptable (single-user)
```

Write-time seed (stripped before commit):

```md
## Problem
<!-- ≤2 sentences · ≤25 words · who hurts, what hurts, when -->
```

Hard caps (block /plan if exceeded):

| File         | Max lines | Max words |
| ------------ | --------- | --------- |
| `idea.md`    | 15        | 60        |
| `prd.md`     | 40        | 250       |
| `tasks.md`   | 60        | 200       |
| `context.md` | 20        | 100       |

After write:

1. Strip all `<!-- … -->` budget seeds.
2. Collapse 2+ consecutive blank lines to 1.
3. For each file run `wc -l` and `wc -w`. If over cap:

```text
✗ {file} {lines}/{cap_l}L · {words}/{cap_w}W — trim {section_over_cap}
```

Halt /plan. Show which sections overflowed.

Soft warnings (surface, do not block):

- `⚠ missing: {section}` — section header absent
- MUST Have must have ≥1 checklist item; Done When must have ≥1.
