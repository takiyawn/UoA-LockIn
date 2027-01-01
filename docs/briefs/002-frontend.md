# Brief 002 — Organise frontend modules
Status: done

## Goal
Group application code by responsibility and keep the Expo build root stable.

## Scope
Extract the screens, routes and favourites storage from App.js. Update imports, contributor guidance and native verification.

## Acceptance criteria
Compare both native exports and resolved Expo config before and after. Preserve identifiers, links, auth, storage and Supabase queries. No backend changes, dependency changes or UI redesign.
