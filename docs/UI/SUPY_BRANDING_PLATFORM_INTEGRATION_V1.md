# SUPY Branding — Android Platform Integration v1

Status: Integration contract; no AOSP overlay is claimed as built.

## Scope
Apply the approved SUPY navy, calm-blue, and silver identity consistently across the phone and tablet system experience while retaining Android's trusted security surfaces.

## Resource source of truth
- Brand identity tokens: `config/ui/branding-tokens.v1.json`
- Android resource package: `platform/android-resources/supy-branding/src/main/res/`
- Master vector artwork: `assets/branding/`

When values differ, the versioned brand token file is the design source of truth. Platform resource mappings must be reviewed against the chosen AOSP release.

## Integration map

| Surface | Intended implementation layer | Guardrail |
|---|---|---|
| Product name and product artwork | AOSP product overlays / product configuration | Do not modify upstream identity globally |
| Launcher icon | SUPY launcher resources | Keep adaptive icon safe zones |
| Settings / About | Settings app resources and approved overlays | Preserve trusted settings flows |
| Quick Settings and status bar | AOSP SystemUI resources and reviewed code | Never hide privacy indicators |
| Lock screen | AOSP Keyguard resources | Never create a parallel credential UI |
| Boot presentation | Product boot animation resources | Keep animation short, static fallback available |
| OEM identity | Per-product overlay/configuration | Branding-only; cannot weaken security defaults |

## Required implementation sequence
1. Select and pin the exact AOSP release and manifest revision.
2. Inspect existing resource names and overlay targets in that branch.
3. Add SUPY product overlay package with explicit overlayable targets.
4. Apply brand resources first to non-security-critical surfaces.
5. Integrate Settings and Launcher artwork.
6. Integrate SystemUI colors only after contrast, privacy-indicator, and accessibility review.
7. Add boot artwork using the selected product's supported boot-animation mechanism.
8. Build the product image and verify each surface on emulator and reference hardware.

## Acceptance tests
- Brand colors match the token source within the chosen rendering pipeline.
- Light and dark modes remain legible.
- Arabic RTL and English LTR layouts remain correct.
- Large font scale and display size do not clip branding or controls.
- Camera/microphone/location privacy indicators remain visible and authoritative.
- Lock-screen credential entry remains platform-owned.
- White Label overlays change approved brand assets only.

## Current limitation
No AOSP baseline, product target, device tree, or build host is selected and validated yet. Therefore this package is prepared source material, not an installed system overlay or bootable SUPY image.
