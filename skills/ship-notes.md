---
name: ship-notes
description: Generate changelog, release notes, and stakeholder summary.
domain: pm
phase: ship
---

Before archiving the feature, read prd.md (Acceptance) and log.md (decisions, completed tasks).

Write `.noku/features/{slug}/release-notes.md` with three sections:

1. **Changelog** — one-line bullets per task in `type: description` format.
2. **Release notes** — user-facing: what's new, why it matters, any breaking changes.
3. **Stakeholder summary** — 3 bullets: shipped, skipped (out-of-scope that stayed out), next.

File moves with the feature to `.noku/archived/{slug}/release-notes.md`.
