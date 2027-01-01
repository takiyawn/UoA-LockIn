# Expo HAS CHANGED

Read the exact versioned docs at https://docs.expo.dev/versions/v54.0.0/ before writing any code.

# AGENTS.md — Shared Project Operating Manual

This is the shared instruction source for humans and coding agents in this repository. Codex reads it directly; Claude Code imports it through `CLAUDE.md`. Client-specific settings belong in `.codex/` and `.claude/`; project records belong in `docs/` and `WORKLOG.md`.

## Working loop

```text
Understand → Brief → Plan → Implement → Document → Verify → Worklog → Handover
```

1. Read this manual, `docs/project-memory.md`, `docs/handover/LATEST.md`, and the relevant brief before substantial work.
2. For non-trivial changes, create or update an active brief from `docs/briefs/TEMPLATE.md` before implementation. Resolve unclear requirements with the user.
3. Map unfamiliar code and affected callers using the codebase-memory tools when available. If unavailable, say so and use focused source inspection.
4. Use relevant planning, test-driven development, debugging, and review methods for the work.
5. Add or update documentation and tests when behavior or project instructions change.
6. Verify the change with appropriate project checks; report exactly what ran and what did not.
7. Add a concise newest-first entry to `WORKLOG.md` after changing repository content.
8. Update `docs/handover/LATEST.md` if work remains in flight.

## Quality and safety

- Keep changes focused and consistent with the surrounding code.
- Remove dead code, unused imports, debug output, and stale comments from files you touch.
- Document public interfaces and non-obvious constraints in the project's established style.
- Record durable architecture or tooling choices in `docs/adr/` using its template.
- Keep credentials, personal data, and other sensitive material out of Git and shared project records.
- Follow the project's explicit authorization boundaries for security testing, production access, and external communications.
- Do not claim a check passed unless it ran successfully in this session.

## Shared project records

Keep one source of truth in `docs/` and `WORKLOG.md`. Re-read a shared file immediately before editing it, preserve history, and avoid replacing other contributors' work. `WORKLOG.md` is newest-first and append-only. The stop hook detects content changes, not authorship or note accuracy.

See [the setup guide](docs/agent-workflow/setup.md) and [the repo policy digest](docs/agent-workflow/repo-rules.md) for activation details.

Use a dated heading with agent and task below the worklog marker. Include Done, Decisions, Verified and Open. Mark completed briefs done. Keep replies concise and give the step count and rough duration before manual instructions.

## UoA-LockIn

- Keep Expo tooling and index.js at the repository root. Application code lives in frontend/src. Read frontend/AGENTS.md for module boundaries. Expo SDK 54 uses React 19.1 and React Native 0.81.5. Follow existing imports and functional components.
- Follow React Navigation 6 in navigation/AppNavigator.js. Preserve the session gate, tab and stack route names and route parameters. Use useAuth() and the shared supabase.js client. Keep the Google OAuth redirect scheme in sync with app.json.
- Use useTheme() tokens, React Native StyleSheet and FONTS from fonts.js. Check both themes and safe areas when changing layouts.
- Use npm ci for a clean install and npm start for Metro. Use npm run ios or npm run android for local native builds when appropriate. Run npm run verify from the root to export both native bundles into ignored dist/verify. There are no unit test, lint or typecheck scripts. Check affected flows on a device when possible and distinguish bundling from runtime verification.
- Keep generated ios/ and android/ local. Preserve package-lock.json unless changing dependencies intentionally. Do not deploy, change live Supabase data or policies, or publish builds without authorization.
