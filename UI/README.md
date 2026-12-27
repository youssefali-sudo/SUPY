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


## App Manager

`apps/AppManagerPage.qml` provides an Arabic RTL, searchable, touch-friendly read-only application inventory screen. Source manifests and installed-package snapshots are shown in separate views. Installed applications remain explicitly unavailable until a trusted platform bridge is connected; empty data is not replaced with mock applications. Declared permissions are labeled as declarations, never as active grants. The UI has no install, launch, uninstall, update, or permission-grant actions.
