# Frontend

Run npm, Expo and EAS from the repository root. Keep assets there alongside app.json.

- src/App.js handles startup and providers. Keep the session gate and React Navigation routes in src/navigation/AppNavigator.js.
- Put route views in src/screens and reusable UI in src/components. Keep screen-specific helpers close to their screen.
- Read auth and theme state through src/contexts. Reuse the font tokens in src/utils/fonts.js.
- Import Supabase and favourites storage from src/services. Never import App.js from a screen. Supabase client code runs on the device, so keep privileged credentials and server operations out of it.
- After navigation changes check loading, signed-out and signed-in states, then open a space from the list and from Home.
