# Handover

## Where things stand
Brief 001 adds shared workflow infrastructure on chore/agentic-workflow-migration for review against master. See WORKLOG.md for executed checks.

## Next steps
Review the hook commands and client trust settings using docs/agent-workflow/setup.md. Confirm any outstanding device checks before relying on runtime behavior.

## Files in play
AGENTS.md is shared through CLAUDE.md. Both client configurations call scripts/agent_hooks/. Keep the Expo plugin enabled when editing Claude settings.

## Landmines
Local environment files and native builds are ignored. Never paste credentials into shared records. A hook script run alone cannot establish client trust.

## How to verify current state
Compare the branch with master using git diff --stat master...HEAD. Run npm start and connect an installed development build. Check login and tabs using a test account without writing production data.
