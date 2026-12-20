---
name: terse-plan
description: Enforce telegraphic style in all /plan files. Optimize for single-viewport human read and LLM token efficiency.
domain: dev
phase: plan
---

Apply to every file written in /plan (`idea.md`, `prd.md`, `tasks.md`, `context.md`):

Style:

- Drop articles and filler: the, a, an, just, simply, basically, really, in order to, that
- One sentence per bullet. No nested sub-bullets.
- Symbols over words: `→` (leads to), `=` (equals), `✓` `✗` `⚠` (status)
- Target line length: 60 chars. Hard wrap at 80.
- No section preamble. Don't restate the heading. First word is the noun.
- No "this feature will…" / "we should…" / "the goal is to…" openings.

Order:

- Critical info at start and end of each file (LLMs lose middle-context attention).
- `prd.md`: Problem first, Done When last.
- `tasks.md`: dependencies declared in footer, not prose.

Layout (cut structural waste — line cap is the binding constraint, not word cap):

- One blank line between sections. Zero inside a section.
- No standalone bold sub-labels on their own line. Inline them with `·`:
  - `**MUST Have**` + bullets → one line `MUST · item · item · item`
  - `**Decision**` + sub-bullets → one line `**Decision** — Status · Reasoning · Next`
- Strip section-budget HTML comments (`<!-- ≤Nw -->`) before commit. They are write-time anchors only.
- Bullets only when items break to multiple lines or carry checkboxes. Otherwise use inline ` · ` separators.

Examples:

`✗ This feature will allow users to be able to reset their password by clicking a link sent to their email address.`
`✓ Users reset password via emailed link.`

`✗ - What: We need to add a new endpoint that handles the password reset request.`
`✓ - What: POST /auth/reset accepts email, sends token.`

`✗ The build will fail if the migration runs before the feature flag is set, which is a tricky part to handle.`
`✓ ⚠ migration must run after flag set → build fails otherwise.`
