# SUPY Core Surface Requirements v1

Status: Requirements draft; no UI implementation is claimed.

## Home / Launcher
- App grid, favorites/dock, app drawer, folders, shortcuts, and local app search.
- User can add, move, and remove shortcuts without uninstalling apps accidentally.
- Search clearly distinguishes on-device results from any optional online result.
- Layout adapts to window size, rotation, font scale, and input method.
- Launcher process recreation must not lose persisted layout.

## Lock screen
- Must integrate with Android Keyguard and platform credential APIs.
- Must respect secure-lock configuration, biometric policy, lockout, and notification privacy.
- No independent password/PIN storage or imitation credential prompt.
- Ambient presentation must not expose redacted content.

## Quick Settings and status area
- Must be implemented as a reviewed AOSP SystemUI integration.
- Show authoritative platform state for radios, battery, connectivity, and privacy.
- Toggling a setting must report failure or unsupported state honestly.
- Protected privacy indicators remain visible.
- Tile availability and behavior follow platform policy and permissions.

## Notifications
- Preserve Android notification channels, importance, grouping, actions, and user controls.
- Respect per-app notification permission and lock-screen redaction.
- Avoid logging notification payloads.
- Provide accessible labels and predictable focus order.

## Settings
- Organize settings by user task, with local search and clear navigation.
- Protected operations delegate to trusted Android settings/controllers.
- Explain unavailable hardware capabilities rather than showing nonfunctional controls.
- Keep core settings accessible offline.

## Tablet and multi-window
- Use navigation rail or persistent side navigation when width permits.
- Use two-pane layouts only when they improve the task.
- Respect freeform/resizable windows and split-screen where supported.
- Never assume the app owns the full display.

## Global acceptance criteria
- Arabic RTL and English LTR both render correctly.
- Large text does not clip critical controls.
- Every icon-only control has an accessible name.
- Touch targets are usable and keyboard focus is visible.
- Loading, empty, error, offline, and unsupported states are designed where applicable.
- No security-sensitive action is implemented only as a visual toggle.