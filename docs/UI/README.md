# SUPY System UI Foundation

This directory defines the implementation contract for SUPY-owned system surfaces.

## Documents
- [System UI foundation](SUPY_SYSTEM_UI_FOUNDATION_V1.md)
- [Core surface requirements](CORE_SURFACE_REQUIREMENTS_V1.md)

## Current status
These are specifications and reviewable requirements. No Android SystemUI, launcher, lock-screen, or settings implementation is included yet. Platform integration remains gated by a selected AOSP baseline and supported device/BSP.

## Native launcher implementation
The first Android app source module is in [`prototypes/supy-launcher-android`](../../prototypes/supy-launcher-android/README.md). It is a selectable launcher prototype only, not a replacement for privileged Android system surfaces. Its build is handled by `.github/workflows/supy-launcher-build.yml`.
