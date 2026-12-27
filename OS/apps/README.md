# SUPY OS application catalog and App Manager foundation

This package provides strict manifest validation, a fail-closed permission
decision primitive, and a read-only source inventory for the App Manager.

## Current behavior

- `validate_manifest()` checks app identity, localized names, version,
  description, entrypoint metadata, and the permission allowlist.
- `load_manifest()` rejects manifests and resolved entrypoints outside the
  application root, including path traversal and symlink escapes.
- `evaluate_permission()` allows a permission only when it is known, declared
  by the app, and explicitly present in the caller-supplied grant set.
- `build_app_catalog()` discovers app source folders deterministically,
  validates manifests, reports invalid entries, and blocks duplicate app IDs.
- The inventory reports declared permissions but never treats them as grants.

## Security boundary

The App Manager foundation is **read-only**. It does not persist grants, display
consent prompts, install, launch, remove, update, create AppArmor profiles,
restrict syscalls, or intercept resource access. The permission policy is an
authorization primitive, not OS enforcement. Platform integration must provide
a trusted grant store and enforce decisions at OS service boundaries.

## CLI

```bash
python TOOLS/supyctl.py app-manager
python TOOLS/supyctl.py apps
python TOOLS/supyctl.py validate-apps
```

A `source_available` entry means only that its source manifest and entrypoint
passed validation. It does not mean the app is installed or launchable.
