---
name: debug
description: Root-cause investigation before any fix. Activates on light-complexity tasks and any `fix:`/`bug:`/`hotfix:` feature.
domain: dev
phase: build
---

Iron law: no code changes until root cause is named.

Before editing any file in a fix task:

1. Reproduce the bug. State the exact command, input, and observed output.
2. Locate the cause. Name the file:line where the wrong behavior originates, not where the symptom appears.
3. Explain in one sentence: cause → effect. No jargon.
4. Only then propose the change.

If reproduction fails: stop, report `⚠ debug: cannot reproduce`, do not patch.
If cause cannot be named after reading the suspect files: escalate task to `[complexity: standard]`, do not guess.
If still unclear, or cause spans 3+ subsystems or concurrency: escalate to `[complexity: complex]` (→ Opus). Still stuck after that: `✗ debug: stuck, needs human`, halt.

Commit message must reference the cause, not the symptom. Example: `fix: clear dictation buffer on session end [TASK-1]` not `fix: empty transcripts`.

Defers to `superpowers:systematic-debugging` if available — that skill's four-phase process supersedes this one.
