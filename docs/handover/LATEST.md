# Handover

## Where things stand
Brief 002 builds on the workflow migration in eb6bc33. Root index.js loads frontend/src/App.js. The Expo project stays at the root so Metro, EAS, local environment files and generated native projects keep their existing paths.

## Next steps
Review the two commits together against master. See WORKLOG.md for verification gaps. Check Google sign-in, tab navigation, space detail, favourites and the timer using a test environment.

## Files in play
Follow frontend/AGENTS.md and docs/project-memory.md. The database is managed outside this checkout. No backend deployment is needed for the file moves.

## How to verify
Run npm run verify from the root for iOS and Android exports. Run npm start with a development build for device checks. Native signing and live services require separate verification.
