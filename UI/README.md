# SUPY OS user interface

The settings screen is implemented as a Qt Quick/QML component at
`UI/settings/SettingsPage.qml`.

## Settings screen contract

- Arabic-first, right-to-left layout with responsive flow for category chips.
- Receives categories from the validated settings catalog through its
  `categories` property.
- Supports category selection and local filtering by title, ID, or capability.
- Emits `settingRequested(settingId)` for the platform integration layer.
- Starts with `platformBridgeAvailable: false`; it does not claim to change
  Wi-Fi, Bluetooth, permissions, biometrics, updates, or other device settings.
- No privileged shell commands or direct hardware writes are performed by QML.

The component is a UI layer, not a complete Settings application yet. A trusted
Ubuntu Touch/Lomiri bridge and persistent preference service must be implemented
and tested before device controls are enabled.

## Visual direction

- Deep navy surfaces with calm blue accents.
- High-contrast Arabic typography and touch-friendly rows.
- Shared SUPY branding assets live in `assets/branding/`.
