---
name: content-review
description: Review content before publish.
domain: marketing
phase: ship
---

For each content file in content/{slug}/:

1. **CTAs:** verify one clear CTA per piece.
2. **Jargon:** flag jargon, suggest plain alternatives.
3. **Voice:** compare against voice.md if exists.
4. **Links:** verify all URLs formatted, no bare links.
5. **Metadata:** verify title, type, channel, status present.

Output `publish-checklist.md`: one checkbox per finding, status: ready | needs-revision.
