# Worklog

Append one entry at the top under the marker after changing tracked or unignored project content. Keep the record factual and preserve earlier entries.

<!-- NEW ENTRIES BELOW THIS LINE -->

## 2027-01-01 — Codex — Organise frontend modules
- **Done** — Moved application code under frontend/src. Extracted routes, map, space detail and favourites, removing the Home import cycle. Imported Alert for the existing occupancy error handler.
- **Decisions** — Keep the Expo project root stable for native builds and EAS. No backend resources were present. See brief 002.
- **Verified** — Baseline and final native exports passed. Resolved public Expo config and exported asset files matched. npm ls and diff checks passed. One-off mock checks covered the auth gate, routes and favourites. A cached iOS simulator build loaded the login logo behind the developer menu.
- **Open** — npm run verify covers native exports only. Android runtime, interactive OAuth, database access and fresh native or EAS builds remain unverified.

## 2027-01-01 — Codex — Adopt shared agent workflow
- **Done** — Merged Claude hooks alongside Expo, added Codex hooks, optional MCP configuration, project instructions and shared records. See brief 001 for scope and provenance.
- **Decisions** — Retained the shared Claude import and root app layout. Omitted the starter landing page and unrelated template history.
- **Verified** — npm ls --depth=0 passed. Offline Metro served iOS and Android development bundles (HTTP 200). Both configured command sets passed isolated context, prompt, clean stop, reminder cap, worklog reset and subsequent edit checks. Fresh Codex returned both context markers with a session model override and one-time hook trust bypass. Fresh Claude wrote a baseline before authentication failed.
- **Open** — Review and trust hooks locally. Verify Claude prompt and stop after login and both clients’ native stop enforcement. No test or lint scripts are defined. A cached iOS simulator build loaded the bundle and displayed the login logo behind development prompts. Sign-in, Android runtime and live services remain unverified.
