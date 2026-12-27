# SUPY OS Brand Guide — v1

## Brand character
SUPY OS should feel calm, capable, secure, modern, and approachable. The identity uses a distinctive shield with a flowing S ribbon to communicate a dependable platform and a connected device experience.

## Official mark
The primary mark is the shield-and-S symbol in `assets/branding/supy-symbol.svg`. The horizontal wordmark is `assets/branding/supy-wordmark.svg`. A single-color fallback is provided in `assets/branding/supy-symbol-monochrome.svg`.

## Color system
| Token | Hex | Intended use |
|---|---|---|
| Navy | `#071A36` | Primary dark surface |
| Deep navy | `#041126` | Boot and immersive backgrounds |
| Blue | `#1676D2` | Primary brand actions |
| Bright blue | `#299FEA` | Active highlights |
| Soft blue | `#8EDFFF` | Secondary highlights |
| Silver | `#DCEBFA` | Borders and neutral logo details |
| White | `#F7FCFF` | Light surfaces and contrast |

Machine-readable tokens live in `config/ui/branding-tokens.v1.json`.

## Typography
Use a neutral modern sans-serif. Prefer the platform's native system sans-serif for Android UI; use a consistent geometric sans-serif for marketing materials. Avoid decorative display fonts in settings, dialogs, and accessibility-critical surfaces.

## Placement and accessibility
- Preserve the supplied SVG aspect ratios and paths.
- Maintain strong contrast against the background.
- Use the monochrome mark when a one-color rendering is required.
- Do not rely on the logo alone to communicate status or navigation.
- Provide accessible text such as “SUPY OS” when the mark is meaningful content.

## Product application
- App icon: use the symbol only, centered with generous safe area.
- Boot screen: use the symbol on deep navy; keep animation restrained and optional.
- Settings/About: use the symbol with the horizontal wordmark.
- OEM/White Label: SUPY Original retains this identity. White Label variants require separately approved customer brand assets and must not imply endorsement by SUPY.

## Status and limitations
This is the initial brand asset package. The SVG files are scalable source artwork. Android adaptive icon XML, density-specific raster exports, boot animation resources, and integration into AOSP SystemUI/product overlays are separate implementation tasks and have not been built by this documentation commit.