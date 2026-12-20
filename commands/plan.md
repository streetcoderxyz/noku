Use latest Opus, highest effort. Subagents: `model: "opus"`.

Read noku.json → domain. Branch prompts: marketing → campaign name · pm → epic name · design → component name · dev → feature name.

Read user's feature description. Load phase: plan skills (`prd-gen`, `feature-scope`, `terse-plan`).

Apply `terse-plan` style to every file. Honor hard caps from `prd-gen`.

0. **Align before writing.** Ask `AskUserQuestion`: (a) item name/slug, (b) scope, (c) framing. Re-slugify if needed. No `.noku/` writes until confirmed.
1. Slugify feature name with datetime prefix: `YYYYMMDDHHmm-lowercase-with-hyphens` (use `date +%Y%m%d-%H%M`).
2. Create `.noku/features/{slug}/` with 5 files: `idea.md`, `prd.md`, `tasks.md`, `log.md`, `context.md`.
3. `idea.md` (≤15 lines · ≤60 words):
   Frontmatter: title, status=idea, priority, impact, effort, source, created, tags.
   Body: 1 sentence trigger/problem/who. Sections: **Inspiration** (≤3 bullets · ≤1 line each) · **Decision** (Status · Reasoning · Next, one line each).
4. `prd.md` (≤40 lines · ≤250 words):
   Frontmatter: title, slug, type, status, priority, created, updated.
   Sections: **Problem** · **Solution** · **Scope** (MUST Have / WON'T Do) · **Technical Approach** (Tricky Parts) · **Edge Cases** · **Done When** · **References** · **Build Log** (empty) · **Retro** (empty).
   Seed each section with HTML-comment budget per `prd-gen` skill.
5. `tasks.md` (≤60 lines · ≤200 words): 2–7 tasks from PRD scope. Per task:
   `## TASK-N · description` (≤8 words)
   `- What:` ≤15 words · `- Why:` ≤15 words · `- How:` ≤20 words · `- Acceptance: [ ]` ≤20 words · `- Context:` ≤10 words
   Footer: `depends: TASK-X · [complexity: light|standard|complex]`
   If a task would touch 5+ files, split it into two tasks.
6. `log.md`: header `# {Feature} — Log`. Empty body.
7. `context.md` (≤25 lines · ≤130 words):
   Frontmatter: title, scope=feature, updated.
   Sections: **Purpose** (one line) · **Session** (current_task, branch, last_commit, next) · **Files** (≤6 entries, `path:Lstart-Lend — role`, populated per-task by /build so resumes skip duplicate reads) · **Decisions** (links to `decisions/NNN-slug.md`) · **Blockers** · **Gotchas**.
   Substantive design choices get promoted to `.noku/features/{slug}/decisions/NNN-slug.md` (Context / Options / Decision / Consequences).
8. Verify caps: `wc -l` and `wc -w` per file. Halt with `✗ {file} {lines}/{cap}L · {words}/{cap}W — trim` if over.
9. Write {slug} to `.noku/active`.
10. Commit: `feat: plan {slug}`.

One task = one commit. If a task touches 5+ files, split it.
