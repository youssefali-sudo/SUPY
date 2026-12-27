# SUPY user interface layer

The active product UI target is Ubuntu Touch + Lomiri. SUPY should integrate
with supported shell and system-app extension points, not present a standalone
launcher as the operating system.

- `config/ui/design-tokens.v1.json` — shared visual tokens.
- `config/ui/branding-tokens.v1.json` — brand token mapping.
- `config/settings/settings-catalog.v1.json` — proposed Settings navigation
  catalog, checked by `scripts/settings/validate_settings_catalog.py`.
- `APPS/supy-notes/Main.qml` — first local-first QML application prototype.

The settings catalog is metadata only. It cannot change radios, permissions,
brightness, lock state, updates, or protected device settings. Those actions
must be delegated to real platform services after integration and security
review. A SUPY system shell is not yet implemented.
