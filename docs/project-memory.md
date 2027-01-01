# UoA-LockIn project memory

## Application
index.js registers App.js. App initializes Sentry, loads fonts, manages the splash screen and mounts ThemeProvider and AuthProvider. ThemeContext.js exposes theme and toggle. Use Space Grotesk for headings and numbers and Inter for body text via fonts.js.

## Navigation and identity
App.js waits for authentication and shows LoginScreen without a session. The signed-in tabs are Map (WebView), Spaces (SpacesList and SpaceDetail native stack), Home and Timer. SpaceDetail reads route.params.space.

AuthContext.js restores the Supabase session, subscribes to auth changes and handles Google OAuth for aucklanduni.ac.nz accounts through Expo AuthSession and WebBrowser using the uoastudyspaces scheme. supabase.js persists sessions in AsyncStorage with automatic refresh. URL session detection is disabled, so preserve explicit callback handling.

## Data and builds
The client references spaces, occupancy, reviews, profiles and sessions plus get_space_ratings and get_leaderboard. Favourites use the local favourites key. Database schema and access policies are outside this checkout.

package.json and package-lock.json define the npm install. app.json holds native configuration. eas.json defines development, preview and production profiles. Development uses a custom development client and an iOS simulator build. Native folders are ignored. npm run web exists but web compatibility requires separate verification.
