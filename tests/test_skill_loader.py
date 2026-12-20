#!/usr/bin/env python3
"""Tests for TASK-1: skill loader logic in CLAUDE.md and command files."""
from __future__ import annotations

import json
import re
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

passes = 0
fails = 0


def ok(msg: str) -> None:
    global passes
    print(f"PASS: {msg}")
    passes += 1


def bad(msg: str) -> None:
    global fails
    print(f"FAIL: {msg}")
    fails += 1


def check(cond: bool, win: str, lose: str) -> None:
    ok(win) if cond else bad(lose)


def has(path: Path, pattern: str) -> bool:
    return re.search(pattern, path.read_text(encoding="utf-8")) is not None


claude = ROOT / "CLAUDE.md"

# 1. CLAUDE.md contains explicit scan instruction
check(
    has(claude, r"Scan `skills/`|Scan `skills/\*"),
    "CLAUDE.md has explicit scan instruction",
    "CLAUDE.md missing explicit scan of skills/",
)

# 2. CLAUDE.md describes domain matching with fallback
check(
    has(claude, r"domain.*absent|domain.*missing|no domain|domain:.*absent"),
    "CLAUDE.md describes no-domain fallback",
    "CLAUDE.md missing no-domain fallback rule",
)

# 3. CLAUDE.md references skills.exclude filter
check(
    has(claude, r"skills\.exclude"),
    "CLAUDE.md references skills.exclude",
    "CLAUDE.md missing skills.exclude reference",
)

# 4. CLAUDE.md references noku.json domain read
check(
    has(claude, r"noku\.json.*domain|noku\.json → domain"),
    "CLAUDE.md references noku.json domain",
    "CLAUDE.md missing noku.json domain reference",
)

# 5. Token budget: wc -w * 1.3 <= 430 (i.e. wc -w <= 330)
words = len(claude.read_text(encoding="utf-8").split())
tokens = words * 13 // 10
check(
    words <= 330,
    f"CLAUDE.md token budget ok ({words} words ≈ {tokens} tokens)",
    f"CLAUDE.md token budget exceeded ({words} words ≈ {tokens} tokens, max 330 words)",
)

# 6–8. Command files invoke the skill loader
for cmd in ("plan", "build", "ship"):
    f = ROOT / "commands" / f"{cmd}.md"
    check(
        has(f, rf"Load phase.*{cmd}|skill loader|phase: {cmd}"),
        f"{cmd}.md invokes skill loader",
        f"{cmd}.md missing skill loader invocation",
    )

# 9. CLAUDE.md describes multi-domain (string or array) support
check(
    has(claude, r"string or array|array.*domain|domain.*array"),
    "CLAUDE.md describes multi-domain array support",
    "CLAUDE.md missing multi-domain array support",
)

# 10. noku.json template domain is an array
tmpl = json.loads((ROOT / "noku.json.template").read_text(encoding="utf-8"))
check(
    isinstance(tmpl.get("domain"), list),
    "noku.json.template domain is an array",
    "noku.json.template domain must be an array",
)

# 11–15. Multi-domain fixture
def matches(file: Path, project_domains: str, phase: str) -> bool:
    skill_phase = ""
    skill_domain = ""
    for line in file.read_text(encoding="utf-8").splitlines():
        if line.startswith("phase:"):
            skill_phase = line.split(":", 1)[1].strip()
        elif line.startswith("domain:"):
            skill_domain = line.split(":", 1)[1].strip()
    if skill_phase != phase:
        return False
    if skill_domain:
        return skill_domain in project_domains.split(",")
    return True


with tempfile.TemporaryDirectory() as tmp:
    tmp_path = Path(tmp)
    dev = tmp_path / "skill-dev.md"
    qa = tmp_path / "skill-qa.md"
    any_ = tmp_path / "skill-any.md"
    dev.write_text("---\nphase: plan\ndomain: dev\n---\ndev skill\n")
    qa.write_text("---\nphase: plan\ndomain: qa\n---\nqa skill\n")
    any_.write_text("---\nphase: plan\n---\ncross-cutting skill\n")

    check(matches(dev, "dev", "plan"),
          "single domain: dev skill matches domain=[dev]",
          "single domain: dev skill should match domain=[dev]")
    check(not matches(qa, "dev", "plan"),
          "single domain: qa skill excluded from domain=[dev]",
          "single domain: qa skill should be excluded from domain=[dev]")
    check(matches(dev, "dev,qa", "plan"),
          "multi-domain: dev skill matches domain=[dev,qa]",
          "multi-domain: dev skill should match domain=[dev,qa]")
    check(matches(qa, "dev,qa", "plan"),
          "multi-domain: qa skill matches domain=[dev,qa]",
          "multi-domain: qa skill should match domain=[dev,qa]")
    check(matches(any_, "dev", "plan"),
          "no-domain skill loads under any domain",
          "no-domain skill should always load")

print()
print(f"Results: {passes} passed, {fails} failed")
sys.exit(0 if fails == 0 else 1)
