# SUPY Launcher — standalone Android UI prototype

This directory contains a historical, optional Android application experiment. It is **not SUPY OS**, not a custom ROM, and not an operating-system image.

The active SUPY OS platform direction is Ubuntu Touch + Lomiri, as recorded in [ADR-0006](../../docs/DECISIONS/ADR-0006-ubuntu-touch-lomiri-platform.md). The Android/AOSP work is retained for historical reference and is not the active implementation path.

## Prototype contents
- Kotlin + Jetpack Compose launcher activity.
- Declares the Android HOME role so the user can select it as their home app.
- Queries activities advertising MAIN/LAUNCHER.
- Adaptive app grid, local app-name filtering, and app launching.
- Arabic-first labels and RTL support.

## Boundaries
This is an ordinary Android application. It does not replace SystemUI, Keyguard, permission controller, Android Settings provider, framework services, or the Android operating system. It has not been built or tested on physical hardware. It must not be represented as a SUPY OS installation image.

The prototype is retained to preserve prior work. Any future reuse or redistribution must first account for the licenses of its Android, Kotlin, Gradle and Jetpack Compose dependencies. No license for this prototype or the repository is declared by this file.
