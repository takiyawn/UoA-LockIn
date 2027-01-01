#!/usr/bin/env python3
"""SessionStart hook: records a session marker for the worklog guard, then injects
repo rules, active briefs, the current handover, and recent worklog context so every
agent session starts with the full picture. Emits hookSpecificOutput.additionalContext."""

import json
import re
from pathlib import Path

from hook_state import hook_input, read_state, snapshot, write_state


def read(path: Path, max_chars: int = 6000) -> str:
    """Read bounded context text; propagate missing required document errors."""
    text = path.read_text(encoding="utf-8", errors="replace")
    return text[:max_chars]


def active_briefs(briefs_dir: Path) -> str:
    """Concatenate briefs whose header declares Status: active."""
    parts = []
    if briefs_dir.is_dir():
        for f in sorted(briefs_dir.glob("*.md")):
            if f.name.upper().startswith(("TEMPLATE", "README")):
                continue
            head = f.read_text(encoding="utf-8", errors="replace")[:400]
            if re.search(r"^Status:[ \t]*active[ \t]*$", head, re.IGNORECASE | re.MULTILINE):
                parts.append(f"--- {f.name} ---\n{read(f, 2500)}")
    return "\n\n".join(parts)


def latest_worklog_entry(worklog: Path) -> str:
    """Return the newest worklog entry (first '## ' section after the marker)."""
    text = read(worklog, 20000)
    if not text:
        return ""
    sections = re.split(r"(?m)^## ", text)
    return ("## " + sections[1])[:1500] if len(sections) > 1 else ""


def main() -> None:
    """Initialize new session state and emit the same shared context for both clients."""
    root, marker, _ = hook_input()
    if read_state(marker) is None:
        write_state(marker, {"baseline": snapshot(root), "blocks": 0})

    rules = read(root / "docs/agent-workflow/repo-rules.md")
    briefs = active_briefs(root / "docs/briefs")
    handover = read(root / "docs/handover/LATEST.md", 3000)
    memory = read(root / "docs/project-memory.md", 3000)
    worklog = latest_worklog_entry(root / "WORKLOG.md")

    blocks = ["# Injected repo context (SessionStart hook)"]
    blocks.append(
        "MANDATES for this session:\n"
        "1. Follow AGENTS.md and the policy rules below — they are binding.\n"
        "2. When codebase-memory tools are available, use them before editing unfamiliar "
        "code. If unavailable, disclose this and use focused source inspection.\n"
        "3. Use relevant planning, testing, debugging, and review methods; see the shared "
        "manual for optional skill integrations.\n"
        "4. The Stop hook requires a content update after changes, with a three-reminder cap. Add a "
        "WORKLOG.md entry. Update docs/handover/LATEST.md if work is left unfinished."
    )
    if rules:
        blocks.append("## Repo policy rules\n" + rules)
    blocks.append("## Active briefs\n" + (briefs or "(none active — create one from docs/briefs/TEMPLATE.md before non-trivial work)"))
    if handover:
        blocks.append("## Current handover (docs/handover/LATEST.md)\n" + handover)
    blocks.append("## Shared project memory (docs/project-memory.md)\n" + memory)
    if worklog:
        blocks.append("## Most recent worklog entry\n" + worklog)

    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "SessionStart",
            "additionalContext": "\n\n".join(blocks),
        }
    }))


if __name__ == "__main__":
    main()
