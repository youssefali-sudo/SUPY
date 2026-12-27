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


## Ubuntu Touch Click package adapter

- `click_adapter.py` validates staged Click metadata against an explicit,
  pinned target profile: framework, supported AppArmor policy versions and
  policy groups must be supplied by the caller.
- It checks package identity/version/hooks, desktop launcher fields, QML
  runtime and entrypoint, AppArmor metadata, and package-relative resources.
- It rejects unknown policy groups, path traversal, symlink traversal and
  shell control characters in launcher commands.
- The adapter does not build `.click` archives, install or launch apps, create
  AppArmor profiles, or change device policy. All three capability flags
  (build/install/launch) remain false.
- See [CLICK_ADAPTER.md](CLICK_ADAPTER.md) for the detailed contract.


## Installed application inventory contract

- `installed_inventory.py` validates a structured snapshot supplied by a future trusted platform bridge; it never executes `click`, `pkcon`, D-Bus, or shell commands.
- It validates the snapshot schema, source and user scope, reverse-domain package IDs, versions, display titles, and duplicate IDs, then returns a deterministic list.
- The result explicitly marks the snapshot as untrusted until a platform bridge authenticates its origin. Install, launch, uninstall, update, and runtime permission enforcement remain unavailable.
- This is a data-contract layer only; it does not discover installed apps on a real device.


## App Manager aggregation service

- `manager_service.py` adapts validated source inventory and an optional installed Click snapshot into the App Manager UI data contract.
- Installed packages remain hidden unless the caller explicitly attests that the platform bridge authenticated the snapshot; this module does not implement that authentication.
- Invalid authenticated snapshots fail closed. The service never invokes system commands or performs install, launch, remove, update, or permission-grant actions.
- Run its contract tests with `python -m unittest discover -s tests -p 'test_supy_app_manager_service.py' -v`.


## Source and installed inventory reconciliation

- `reconciliation.py` compares validated source manifests with an installed inventory only when a trusted bridge snapshot is available.
- It reports matching versions, version differences, source-only apps, installed-only apps, and blocked source entries as separate states.
- When no authenticated installed inventory exists, reconciliation is `null`: the system does not incorrectly label source apps as uninstalled.
- Reconciliation is informational only; it cannot install, update, launch, remove, or repair applications.
- Tests: `python -m unittest discover -s tests -p 'test_supy_app_reconciliation.py' -v`.



## Persistent application permission decisions (v1)

- `permission_store.py` stores per-user, per-app, per-permission decisions in SQLite.
- Decisions are deny-by-default; only an explicit `allow` creates an effective grant. A later deny or revoke removes it from the effective grant set.
- The audit table records grant/deny/revoke transitions in the same database transaction as the current decision.
- User and app scopes are part of the primary key, preventing one user's grant from authorizing another user or app.
- The store rejects undeclared/unknown permissions and refuses a symlink database path.
- Tests: `python -m unittest discover -s tests -p 'test_supy_permission_store.py' -v`.

**Important boundary:** this is persistent policy state, not a trusted consent screen, authenticated user identity provider, tamper-proof audit log, or OS resource enforcement. Production integration must protect the database, authenticate the user, and check decisions at each privileged service boundary. No app is granted real device access by this module alone.



## SUPY Permission Broker Protocol v1

- Protocol identifier: `SUPY-PERM/1`; request envelope fields are exact and unknown/missing fields are rejected.
- Each request binds app identity, declared permission, resource, operation and UUID request ID. A fixed permission-to-operation map prevents permission/operation substitution.
- The broker first requires SUPY-TRUST/1 verification of the complete canonical manifest, then checks the persistent user/app grant. Missing or invalid trust is denied even when a permission grant exists. It stores each well-formed request ID once; duplicate IDs are denied as replay attempts, including after process restart.
- The broker returns a decision only. It does not itself perform calls, open devices, access files, send SMS, or invoke privileged commands.
- Signature verification is delegated to a trusted platform verifier backed by protected publisher keys; the Python trust registry does not itself implement cryptography or establish a root of trust. A trusted platform adapter must authenticate the IPC peer and user, derive app identity from the OS (never from untrusted request text), and enforce the decision at the resource service boundary.
- Tests: `python -m unittest discover -s tests -p 'test_supy_permission_protocol.py' -v`.

## SUPY Trust Registry v1

- trust_registry.py binds an app ID and publisher/key identifiers to the SHA-256 digest of the complete canonical manifest.
- Signature verification is delegated to an injected trusted verifier. The verifier receives publisher ID, key ID, deterministic signature payload, and signature text.
- Missing registry entries, digest mismatches, malformed metadata, verifier errors, and non-true verification results all fail closed as untrusted.
- The module intentionally does not implement cryptography, manage publisher keys, establish a root of trust, or authenticate the verifier. A production platform adapter must connect it to a protected publisher-key store and a reviewed signature implementation.
- Tests: python -m unittest discover -s tests -p 'test_supy_trust_registry.py' -v.


## SUPY Resource Security Boundary v1

- `resource_guard.py` accepts only a peer identity marked as authenticated from system D-Bus credentials and validates the unique sender name and numeric Unix UID.
- A platform-supplied identity resolver must map the sender and UID to an OS-managed app ID and authenticated user ID. Caller-provided request identity must match both the resolver result and the verified app manifest.
- The guard then applies SUPY-TRUST/1 and SUPY-PERM/1, including persistent per-user grants and request replay checks.
- Missing credentials, resolver errors, unresolved identities, and identity mismatches fail closed.
- The module returns an authorization decision only. It does not execute resource operations or prove that a production resolver is correctly backed by AppArmor, package ownership, process credentials, or a login manager.
- Tests: `python -m unittest discover -s tests -p 'test_supy_resource_guard.py' -v`.



## SUPY Resource Dispatcher v1

- `resource_dispatcher.py` routes only explicitly registered resource/operation pairs to trusted in-process handlers; unregistered operations fail closed.
- Dispatch requires a non-serializable `AuthorizationTicket` issued by `authorize_resource_ticket()` after the existing peer-identity, publisher-trust, permission-grant, and replay checks succeed. A caller-supplied dictionary such as `{"allowed": true}` is not accepted.
- The ticket binds the resolved app/user identity, peer UID, request ID, resource and operation. The identity resolver is called once per authorization attempt; the ticket uses the identity resolved during that check.
- Tests: `python -m unittest discover -s tests -p 'test_supy_resource_dispatcher.py' -v`.

**Boundary:** this dispatcher is an in-process integration seam only. It is not an IPC service, kernel security boundary, AppArmor policy, or proof of process identity. No privileged handlers are registered by default, and no telephony, camera, microphone, network, or filesystem device operation is implemented by this module. Production use still requires a platform-owned authenticated resolver, trusted key store/verifier, service-side enforcement and AppArmor confinement.


## Authenticated installed inventory boundary v1

- The App Manager no longer accepts a caller-supplied `bridge_authenticated=True` boolean.
- `authenticate_installed_snapshot()` first validates the Click inventory schema, then requires an injected verifier to return literal `True`; false, missing, malformed and throwing verifiers fail closed.
- The result is an in-process `AuthenticatedInstalledSnapshot` wrapper whose constructor requires a module-private issuer token. Its canonical JSON payload is private and every `inventory` read returns a defensive copy, so later mutation of the caller input or a consumer copy cannot alter the accepted snapshot. The manager accepts only that wrapper.
- This is a safer in-process contract, not cryptographic attestation by itself. Production must supply a platform-owned verifier that authenticates the D-Bus peer, binds the response to a fresh request/nonce and derives package ownership from the OS. The repository does not yet contain that production bridge.
- Tests cover raw snapshot rejection, boolean rejection, forged wrapper rejection, verifier failure, non-JSON rejection, detached input, defensive reads and successful normalization with a test verifier.
