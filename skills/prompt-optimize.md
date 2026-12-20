---
name: prompt-optimize
description: Enforce LLM API call best practices before task commit.
domain: dev
phase: build
---

When code constructs an LLM API call, check before committing:

- Prompt uses a named constant (e.g. `PROMPT_TEMPLATE`), not an inline string → `⚠ prompt-optimize: template ref missing`
- Static content appears before dynamic content in the prompt string → `⚠ prompt-optimize: static prefix missing`
- `max_tokens` is set explicitly on every API call → `⚠ prompt-optimize: max_tokens cap missing`

Flag violations and resolve before commit.
