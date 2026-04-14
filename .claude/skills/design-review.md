---
name: design-review
description: Review design deliverables before handoff.
domain: design
phase: ship
---

For each deliverable in design/{slug}/:

1. **Dimensions:** verify matches prd.md spec.
2. **Contrast:** WCAG AA (4.5:1 normal, 3:1 large).
3. **Responsive:** verify mobile/tablet/desktop variants if required.
4. **Format:** SVG for vectors, PNG for rasters.
5. **Tokens:** verify tokens.json used consistently.

Output `handoff.md`: checklist with pass/fail, dev notes, asset inventory.
