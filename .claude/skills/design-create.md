---
name: design-create
description: Generate design deliverables.
domain: design
phase: build
---

For each design task:

1. Read constraints from prd.md.
2. If `tokens.json` exists in project root, use those design tokens.
3. Generate deliverable as SVG, HTML, or React component.
4. Prefer SVG for icons/illustrations, HTML for layouts, React for interactive.
5. Apply constraints: dimensions, colors, spacing from brief.
6. Name files: `{slug}-{deliverable}.{ext}`.
7. Place in project's design output directory or `design/{slug}/`.
