# SUPY Launcher — Android prototype

First native Android application module in the SUPY repository.

## Implemented in source
- Kotlin + Jetpack Compose launcher activity.
- Declares the Android HOME role so the user can select it as their home app.
- Queries only activities advertising MAIN/LAUNCHER.
- Adaptive app grid, local app-name filtering, and app launching.
- Arabic-first labels and RTL support.

## Build
Requirements: JDK 17, Android SDK platform 35, build tools 35.0.0, Gradle 8.9.
Run from this directory: `gradle :app:assembleDebug`.
Expected output: `app/build/outputs/apk/debug/app-debug.apk`.

## Boundaries
This is a launcher application prototype, not a custom Android ROM. It does not replace SystemUI, Keyguard, permission controller, Android Settings provider, or framework services. It has not yet been built or tested on physical hardware. App icons are letter tiles in this first slice; adaptive icons and wallpaper support remain future work. Android controls selection of the default Home app.
