# SUPY Android Platform Resource Overlay Contract v1

Status: implementation contract; no Runtime Resource Overlay (RRO) package is claimed as built.

## Purpose

Define the safe path from the versioned SUPY brand tokens to Android platform resources. The current resource folder is a source package, not an overlay installed by an AOSP product.

## Source of truth

- Brand palette: `config/ui/branding-tokens.v1.json`
- Android source resources: `platform/android-resources/supy-branding/src/main/res/`
- Resource consistency validator: `scripts/aosp/validate_brand_resources.py`

The validator checks the current color and string XML against the brand-token file. It does not compile resources, generate an `idmap`, or prove product inclusion.

## Overlay design rules

1. Pin the exact AOSP manifest revision before authoring an overlay.
2. Inspect the target package's resource declarations and `overlayable.xml` in that exact checkout.
3. Use a product-owned RRO package with explicit target package, overlayable name, partition placement, and activation policy supported by that branch.
4. Never guess resource identifiers, target package names, overlayable groups, or partition paths.
5. Keep overlays limited to SUPY-owned identity and approved visual resources. Do not overlay authentication, permission decisions, privacy indicators, keyguard credential flows, verified-boot state, or security enforcement.
6. Keep product-specific brand choices separate from upstream AOSP defaults. White Label changes must use the same reviewed allowlist.
7. Do not enable broad or mutable overlay policies merely to make an overlay apply.
8. Record the exact resource mapping, source revision, build output, and test evidence for every overlay.

## Initial rollout order

| Stage | Surface | Gate |
|---|---|---|
| 0 | SUPY resource source validation | Token/XML validator and tests pass |
| 1 | Product name and approved boot artwork | Exact product mechanism confirmed in AOSP |
| 2 | Launcher identity | Actual launcher target and adaptive icon behavior verified |
| 3 | Settings About / non-sensitive presentation | Exact resource names and RTL/LTR reviewed |
| 4 | SystemUI decorative colors | Contrast, accessibility, privacy indicator and regression review |
| Blocked | Keyguard, credential, permission and privacy-critical surfaces | No branding overlay planned |

## Required verification

- Compile the resource package against the pinned AOSP tree.
- Confirm target package and overlayable declarations from source.
- Build the overlay and inspect generated `idmap` / overlay state using branch-supported tools.
- Verify day/night behavior, contrast, RTL/LTR, font scaling, cutouts, phone/tablet layouts, and adaptive icon masks.
- Confirm privacy indicators and trusted security surfaces remain platform-owned.
- Build and boot the actual SUPY product image before marking integration complete.

## Current status

The existing Android color and string resources are prepared source files. They are not yet an RRO, not included in an AOSP product, and not compiled into a system image. This contract intentionally blocks guessed mappings until the source checkout exists.
