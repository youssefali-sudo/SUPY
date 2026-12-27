# SUPY OS application catalog

This package is the first executable metadata layer for system applications.
It validates app identity, localized names, version, entrypoint containment,
and a small allowlist of declared permission names.

## Current behavior

- `validate_manifest()` checks the manifest structure and permission allowlist.
- `load_manifest()` reads UTF-8 JSON, rejects a manifest outside its app root,
  rejects path traversal (including resolved symlink escapes), and requires the
  declared entrypoint to exist as a file.
- `APPS/supy-notes/manifest.json` is the first catalog entry.

## Security boundary

This is metadata validation only. It does **not** install or launch applications,
create OS sandbox profiles, enforce permissions at runtime, verify signatures,
or make untrusted apps safe. Runtime enforcement and package signing must be
implemented before third-party app installation is enabled. The registry never
executes an entrypoint or imports application code.

## Test

`python -m unittest tests.test_supy_app_registry -v`
