# Agent setup

Open the repository root in Codex or Claude Code. Both clients share `AGENTS.md`, `WORKLOG.md`, and `docs/`; Claude imports the shared manual from `CLAUDE.md`.

## Requirements

- Git
- Python 3.10 or newer for the shared hook scripts
- Codex CLI or Claude Code, installed and authenticated according to the vendor's instructions

## Hooks

The `.codex/hooks.json` and `.claude/settings.json` files call the same scripts under `scripts/agent_hooks/` for session start, prompt submission, and stop. Review and trust project hook settings in each client. Start a fresh session from the Git root after changing hook configuration.

The stop hook compares the current checkout with a per-session baseline. After repository content changes, it asks for a `WORKLOG.md` content update. It allows stopping after three reminders to prevent loops. It detects file content changes, not authorship or the quality of the entry. Ignored files are outside its check; read `AGENTS.md` for the full limits.

## Optional codebase memory

This repository includes `.mcp.json` for Claude Code using `codebase-memory-mcp`. Install and configure that server for your machine, approve it in Claude Code, and verify it with `/mcp`. In Codex, register the same MCP server in user configuration if needed. Index the Git root for each project. If the MCP tools are unavailable, agents should disclose this and use focused code inspection.

## Optional Superpowers skills

Install Superpowers according to its current documentation, then expose its skills through the discovery locations supported by your clients. Restart the clients and confirm skill discovery. Avoid duplicate installations that expose conflicting versions.

## Verify activation

In a new session, confirm that shared policy and project context load. Inspect the configured hooks in each client. Hook configuration being syntactically valid does not prove that the client trusted or executed it.
