# SUPY Settings Experience v1

**Status:** Information architecture and routing contract proposed; no Settings app implementation is claimed.

## Product intent

Provide one Arabic-first, fully localized settings information architecture for SUPY phones and tablets, with English LTR support. The same catalog adapts to compact, medium, and expanded windows using the existing SUPY design tokens.

## Navigation model

- Compact phone: single-pane category list, then category detail.
- Medium: navigation rail or compact side navigation with a detail pane when appropriate.
- Expanded tablet: persistent navigation and two-pane category/detail layout.
- Search: local catalog search across Arabic and English labels. Search results identify the category and never imply that a capability exists on unsupported hardware.
- Every category and setting has a stable machine-readable ID in `config/settings/settings-catalog.v1.json`.

## v1 categories

1. الشبكة والاتصال
2. الشاشة
3. الصوت والاهتزاز
4. الخصوصية
5. الأمان
6. التطبيقات
7. النظام والتحديثات

## Trust and ownership contract

- `android_platform`: launch the trusted Android Settings, Permission Controller, Keyguard, Role Manager, or other platform-owned flow. SUPY Settings must not recreate the sensitive dialog.
- `supy_settings`: SUPY-owned presentation or a preference backed by a supported Android API.
- `supy_platform`: future SUPY platform service integration. Until implemented, show a clearly labeled unavailable/planned state.

Security-critical rows are not ordinary switches. Permissions, biometrics, screen lock, reset, verified-boot status, encryption status, and updates must use trusted platform surfaces or read-only authoritative platform status. No fake success state is permitted.

## Capability and state model

Each row must handle:
- loading
- available
- unsupported hardware / unavailable API
- permission denied
- offline, when remote information is involved
- recoverable failure

The UI displays the state returned by Android. It must not infer success from a tap or locally cached toggle. Unsupported capabilities remain discoverable only with an explanatory unavailable state, or are hidden according to the final product policy.

## Search and accessibility

- Arabic is the default locale; English LTR is supported.
- Search indexes both Arabic and English names, category names, and stable IDs.
- Screen readers receive a meaningful label, category context, and current authoritative state.
- All controls meet the existing 48dp minimum touch target.
- Respect font scaling, keyboard focus, RTL mirroring, cutouts, system insets, and display size.
- Do not expose sensitive values in search suggestions, logs, or analytics.

## Offline behavior

Core navigation, search, display preferences, and locally available device information remain usable offline. Cloud-dependent update metadata may show an offline state; local update verification must never be skipped.

## Acceptance gates

- Catalog JSON parses and conforms to the reviewed structure.
- Every item has a unique stable ID and an explicit owner, operation, sensitivity, capability, and offline policy.
- Every critical item routes to an Android-owned operation or read-only platform status.
- RTL/LTR, large text, keyboard, screen reader, and compact/medium/expanded behavior are tested.
- Unsupported hardware and failures are represented honestly.
- Platform integration is not marked complete until built and tested on the selected AOSP target and reference device.

## Explicit non-goals

This specification does not implement Wi-Fi, Bluetooth, permissions, keyguard, biometrics, encryption, OTA, or any other privileged system function. It does not create a fake Android Settings app and does not grant privileged permissions.
