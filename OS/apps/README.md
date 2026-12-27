# SUPY OS application catalog

This package provides strict manifest validation and a fail-closed permission
decision primitive.

## Current behavior

- `validate_manifest()` checks app identity, localized names, version,
  description, entrypoint metadata, and the permission allowlist.
- `load_manifest()` rejects manifests and resolved entrypoints outside the
  application root, including path traversal and symlink escapes.
- `evaluate_permission()` allows a permission only when it is known, declared
  by the app, and explicitly present in the caller-supplied grant set.
- Unknown, undeclared, malformed, or ungranted permissions are denied.

## Security boundary

The permission policy is an authorization primitive, **not OS enforcement**.
It does not persist grants, display a consent prompt, install or launch apps,
create AppArmor profiles, restrict syscalls, or intercept resource access.
The platform integration must provide a trusted grant store and enforce every
decision at the relevant OS service boundary before third-party apps can be
considered sandboxed. The registry never executes app code.

## Tests

`python -m unittest discover -s tests -p 'test_supy_app_registry.py' -v`

`python -m unittest discover -s tests -p 'test_supy_permission_policy.py' -v`
