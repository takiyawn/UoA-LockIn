#!/usr/bin/env python3
"""UserPromptSubmit hook: reinforces the repo policy with a compact digest on every
prompt. Kept deliberately tiny so it costs almost nothing in context; the full rules
are injected once at SessionStart."""

import json

DIGEST = (
    "[repo-policy reminder] Binding rules for this turn: "
    "(1) use codebase-memory before editing unfamiliar code when available; "
    "(2) use relevant planning, testing, debugging, and review methods; "
    "(3) match project style and keep changes focused; "
    "(4) document behavior and decisions in the project's established style; "
    "(5) substantial work needs an active brief in docs/briefs/; "
    "(6) append to WORKLOG.md after repository changes (the Stop hook prompts) and update "
    "docs/handover/LATEST.md if unfinished. Full policy: docs/agent-workflow/repo-rules.md"
)


def main() -> None:
    """Emit the common policy reminder using both clients' context JSON contract."""
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "UserPromptSubmit",
            "additionalContext": DIGEST,
        }
    }))


if __name__ == "__main__":
    main()
