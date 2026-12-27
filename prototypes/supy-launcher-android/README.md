# SUPY Launcher — standalone UI prototype

This module is retained only as an optional interface experiment. It is **not SUPY OS**, not a custom ROM, and not the main product build.

The SUPY OS product is being developed as an AOSP-derived Android operating system. The primary platform engineering work is documented in [AOSP platform engineering](../../docs/AOSP/README.md).

## Prototype contents
- Kotlin + Jetpack Compose launcher activity.
- Declares the Android HOME role so the user can select it as their home app.
- Queries activities advertising MAIN/LAUNCHER.
- Displays each installed app's actual icon through Android `PackageManager.getApplicationIcon()`; SUPY's shield/S brand is reserved for SUPY identity and is not reused as every app icon.
- Uses a per-app initial only as a fallback if Android cannot load an app icon.
- Adaptive app grid, local app-name filtering, and app launching.
- Arabic-first labels and RTL support.

## Boundaries
This is an ordinary Android application. It does not replace SystemUI, Keyguard, permission controller, Android Settings provider, framework services, or the Android operating system. It has not been built or tested on physical hardware. It must not be represented as a SUPY OS installation image.

Future work on this prototype is lower priority than AOSP source integration and reproducible operating-system builds.
