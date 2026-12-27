# SUPY About — Native Settings Integration Contract v1

- Status: Platform integration specification
- Product: SUPY OS, AOSP-derived phone and tablet operating system
- Owner: Android Settings / SUPY platform identity layer
- Prerequisites: Pinned AOSP manifest, successful unmodified baseline, inspected Settings source and resource policy
- Implementation status: Not implemented in an AOSP source tree; no Settings screen, overlay, image or device behavior is claimed

## 1. Goal

Define the first low-risk, user-visible SUPY identity surface inside the real Android Settings application. About SUPY must be a native Settings destination backed by authoritative platform properties and services, not a web page, standalone app, or mock screen.

The surface introduces SUPY identity while leaving Android's device, security, update and regulatory ownership intact.

## 2. Placement and navigation

- Entry point: System > About device (or the exact equivalent in the pinned AOSP Settings branch).
- SUPY identity section: SUPY OS with the approved shield/S mark and localized product name.
- Use the existing Settings navigation, search indexing, accessibility and preference framework.
- Do not add a parallel settings application or duplicate the complete Android About device page.
- Exact preference class, resource IDs, fragment path, package structure and Android.bp integration must be determined from the pinned source tree. Do not guess them in advance.

## 3. Data contract

| Field | Source of truth | Display policy |
|---|---|---|
| Product name | SUPY-owned product identity resource / approved ro.supy.product metadata | Localized display name SUPY OS |
| Brand | Approved ro.supy.brand metadata | SUPY |
| Device family | Approved ro.supy.device_family metadata | Human-readable phone/tablet family only; not a hardware compatibility claim |
| Release track | Approved ro.supy.release_track metadata | Explicitly label development builds; never imply stable/production |
| UI variant | Approved ro.supy.ui.variant metadata | Display Original or approved OEM identity only |
| Android version | Android framework authoritative version APIs | Read-only; do not hardcode |
| Build number / fingerprint | Android framework build properties | Read-only; follow platform disclosure policy |
| Security patch level | Android framework authoritative security patch property | Read-only; do not calculate or fabricate |
| Update status | Platform updater / update service, only when actually integrated | Show actual service state; otherwise omit or mark unavailable |

Unknown, missing, malformed or inconsistent SUPY metadata must produce a safe fallback and diagnostic signal; it must not crash Settings or invent a value.

## 4. Trust boundaries

- About SUPY is informational. It does not grant privileges or modify system security state.
- All Android version, build, patch and update data comes from platform APIs or read-only platform properties.
- Do not expose serial numbers, IMEI, account identifiers, persistent device identifiers or sensitive hardware identifiers on the SUPY-branded summary surface.
- Any legally required regulatory identifiers remain in their platform-owned location and follow the target's disclosure rules.
- Do not add certified, secure, verified, supported, up to date or similar claims unless the corresponding evidence and authoritative platform state exist.
- Do not offer bootloader, Verified Boot, encryption or patch-level controls here. These remain platform-owned and read-only where shown.
- OEM White Label values are constrained to reviewed presentation metadata. They cannot replace or weaken security status, update ownership or platform provenance.

## 5. Localization and adaptive layout

- Arabic is the default SUPY locale; English LTR is supported.
- Use Android resource localization and framework layout direction, not manual string reversal.
- Support compact, medium and expanded window sizes using the host Settings layout patterns.
- Keep the SUPY mark proportionate and secondary to essential device information.
- Respect font scaling, display size, contrast, accessibility focus and screen-reader descriptions.
- No custom full-screen takeover, forced animation or network dependency is required.

## 6. Resource and code integration sequence

1. Pin and sync the exact AOSP manifest revision.
2. Build and boot the unmodified AOSP baseline.
3. Inspect the Settings package, About-device navigation, preference architecture, resource IDs, overlayable declarations and existing tests.
4. Choose the narrowest supported extension point in that exact branch.
5. Add only SUPY identity resources and read-only metadata presentation first.
6. Add product-specific build integration only after the target product and package ownership are confirmed.
7. Add localized UI tests and metadata fallback tests.
8. Build, boot and verify on the selected Cuttlefish baseline before considering physical hardware.

Do not create guessed RROs, Android.bp modules, Settings package patches, PRODUCT_PACKAGES entries or product inheritance references before source inspection.

## 7. Acceptance and evidence gates

- Settings navigation reaches the SUPY identity section without a parallel app.
- Android version, build and patch values match platform APIs exactly.
- SUPY properties are read-only and correctly fall back when absent.
- Development builds are visibly identified as development.
- No sensitive device identifiers are exposed on the summary surface.
- Arabic RTL, English LTR, accessibility and compact/expanded layouts pass tests.
- AOSP baseline and SUPY product builds succeed; emulator boot evidence and screenshots are recorded.
- No security or compatibility claim is made without its corresponding test evidence.

## 8. Explicit non-claims

This contract does not implement the Android Settings app, About device fragment, OTA updater, Verified Boot reporting, encryption reporting, device identity service or any privileged operation. It does not prove that the current product-property fragments are included in an AOSP build.

## 9. Current blocker

No AOSP source checkout, resolved manifest revision, successful baseline build, or product target exists yet. Concrete Settings source changes must wait for those prerequisites.
