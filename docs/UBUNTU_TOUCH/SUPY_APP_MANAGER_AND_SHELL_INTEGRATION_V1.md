# SUPY App Manager and Lomiri shell integration plan v1

- Status: Integration plan; not a device implementation
- Active platform direction: Ubuntu Touch + Lomiri
- Scope: application lifecycle, catalog, trusted shell boundaries
- Related source: `OS/apps/`, `APPS/`, `UI/`

## 1. Why this boundary exists

SUPY's internal application manifest is a project-level source contract. It is
not an Ubuntu Touch Click package manifest and is not sufficient to install or
launch an application. The App Manager must therefore have a platform adapter
rather than pretending that source folders are installed apps.

Ubuntu Touch Click applications use package metadata, a desktop launcher entry,
and an AppArmor policy declaration. The platform owns confinement and app
lifecycle. SUPY must preserve those controls and must not create a parallel
untrusted installer or launcher.

## 2. Intended architecture

```text
SUPY App Manager UI
        |
        v
SUPY App Catalog (source + installed inventory adapters)
        |
        +---- SUPY manifest validator
        |
        +---- Click package metadata adapter (future)
        |
        +---- Installed-app inventory from platform (future)
        |
        v
Trusted Lomiri / Ubuntu Touch services
        |
        +---- Click package manager
        +---- AppArmor / click-apparmor confinement
        +---- lomiri-app-launch lifecycle
        +---- desktop entries and application metadata
```

The diagram is a target architecture, not a currently connected runtime.

## 3. App Manager milestones

### A. Implemented: source inventory

- Discover application source folders deterministically.
- Validate SUPY manifests and entrypoints using the shared registry.
- Reject symlinked app directories and invalid entrypoint escapes.
- Block all entries sharing a duplicate application ID.
- Report declared permissions separately from grants.
- Keep install, launch, update and uninstall capabilities false.

### B. Next: platform package adapter

Before installation is considered, define a versioned adapter that:

- Validates the Click package structure and package identity.
- Checks the desktop entry, icon resource and launch target.
- Checks the AppArmor policy declaration against the platform's supported
  policy groups and review requirements.
- Maps only explicitly supported SUPY permissions to platform policy groups.
- Rejects unknown or over-broad permission mappings.
- Reads installed package state from the platform's authoritative package
  manager rather than inferring it from source directories.

No package installation command is exposed by the current App Manager.

### C. Later: trusted lifecycle integration

Only after the target Ubuntu Touch baseline and device are qualified:

- Use the platform package manager for install, update and removal.
- Use Lomiri's application lifecycle and URL dispatch facilities.
- Read installed app state from platform-owned services.
- Display platform permission/confinement state without fabricating grants.
- Keep package operations behind a narrow service boundary with authorization,
  audit records and explicit user confirmation.

The SUPY App Manager must never execute an app entrypoint directly.

## 4. Lomiri shell integration

SUPY will customize and integrate with the existing Lomiri shell rather than
shipping an ordinary app that imitates trusted system surfaces.

| Surface | Integration direction |
|---|---|
| Home / app grid | SUPY-owned experience integrated with Lomiri app discovery and launch |
| App lifecycle | Delegate to platform app-launch services |
| URL / intent routing | Delegate to platform URL dispatcher |
| Status indicators | Extend approved Lomiri indicators; do not spoof system state |
| Settings | SUPY navigation may be branded; privileged operations remain platform-owned |
| Permission prompts | Preserve platform trust-store and AppArmor flows |
| Lock / authentication | Remain entirely platform-owned |
| Notifications | Preserve platform notification and redaction behavior |

No custom lock screen, permission dialog, notification shade, or fake system
indicator is part of this workstream.

## 5. Required security invariants

- Source availability is not installed status.
- A manifest declaration is not a permission grant.
- A permission-policy decision in Python is not runtime enforcement.
- AppArmor confinement must be generated and applied by the trusted platform
  package flow, not by the UI.
- Package identity and metadata must be validated before platform handoff.
- App launch must use the platform lifecycle, never arbitrary shell execution.
- Privileged operations require a trusted service boundary and explicit policy.
- Invalid, ambiguous, duplicate, or unsupported package metadata fails closed.

## 6. Exit criteria for implementation

The adapter work may begin only after the project has pinned a reproducible
Ubuntu Touch baseline and selected a qualified reference device. It must then
pass package-fixture tests, policy-mapping tests, integration tests against the
platform package manager, and confinement verification on the target.

## 7. Upstream references

- UBports Click package and AppArmor packaging:
  https://docs.ubports.com/en/latest/appdev/platform/click.html
- UBports AppArmor policy groups:
  https://docs.ubports.com/en/latest/appdev/platform/apparmor.html
- UBports platform architecture and Lomiri components:
  https://ubports.com/architecture
- UBports port bring-up and AppArmor integration:
  https://docs.ubports.com/en/latest/porting/configure_test_fix/index.html

These references describe upstream platform behavior. They do not mean SUPY has
implemented or tested the corresponding integration.
