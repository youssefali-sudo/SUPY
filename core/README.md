# SUPY Core — board-independent system layer

SUPY Core is the SUPY-owned layer shared across supported boards. It is not a replacement kernel and it is not a generic firmware image.

## Product boundary

The first implementation target remains Ubuntu Touch + Lomiri, as selected in ADR-0006. SUPY Core sits above upstream operating-system services and below the SUPY user experience:

1. Upstream operating-system base: Ubuntu Touch root filesystem, systemd, D-Bus, AppArmor, networking, display stack, package/update services and Lomiri.
2. SUPY Core: product identity, policy defaults, capability registry, device-profile contract, SUPY settings integration, diagnostics interfaces and release metadata.
3. Board support package (BSP): board-specific boot configuration, kernel/device tree, firmware and hardware provider implementation. This is supplied or reviewed for each board; it is never guessed by the generic core.
4. SUPY experience: Arabic-first phone/tablet interface, system settings integration and SUPY applications.

## What is shared and what is board-specific?

| Shared in SUPY Core | Must be supplied per board |
|---|---|
| Product identity and release policy | Bootloader and boot chain configuration |
| Common settings model | Kernel, device tree and hardware drivers |
| Capability names and status model | Firmware and vendor components where required |
| D-Bus/service integration contracts | Display, touch, audio, modem, camera and sensor providers |
| Security and update policy | Verified recovery path and board-specific update layout |
| Arabic/English and adaptive UX requirements | Memory/storage layout and power-management integration |

## Provider interface

The stable C interface in core/include/supy/platform/provider_v1.h defines a narrow, versioned boundary between SUPY Core and a board provider. It is capability-oriented. It does not expose arbitrary shell execution, raw device writes, bootloader control, or unrestricted privileged operations.

A provider reports identity and whether a capability is available. Actual privileged operations remain owned by upstream operating-system services and their permission model.

## Board profile

A board profile is declarative metadata, not a driver and not proof that the board works. Start from config/platform/board-profile.template.json. The validator checks structure and prevents an incomplete template from being described as qualified.

## Non-goals

- No promise that one image boots on every board.
- No generic replacement for Linux kernel drivers, Halium or vendor firmware.
- No Android APK or launcher as the system deliverable.
- No copying proprietary vendor binaries into the repository.
- No device flashing or hardware changes during this software-only phase.

## Current implementation status

- [x] Shared-core / board-support boundary documented.
- [x] Versioned C provider interface drafted.
- [x] Board-profile template and structural validator added.
- [x] Initial read-only capability registry service source and D-Bus API.
- [x] systemd/D-Bus activation and least-privilege service templates.
- [x] CMake build and automated registry contract test.
- [ ] Reviewed board-provider loading and real hardware capability reporting.
- [ ] Ubuntu Touch package integration.
- [ ] Build against pinned upstream source.
- [ ] Boot and hardware qualification on a declared board.

The checked items are repository artifacts only; they do not claim a bootable SUPY image.


## Initial capability service (v0.1.0)

Source: `core/src/capability_service/`.

The service exports the read-only system-bus name `org.supy.Core1` at
`/org/supy/Core1`, interface `org.supy.Core1`:

- `GetVersion()`: returns the service contract version.
- `GetSnapshotJson()`: returns board metadata and the capability registry.
- `GetCapabilityState(id)`: returns one normalized capability state.

The initial implementation reads only bounded device-tree model metadata (when
available) and kernel/architecture information. It does not load external
provider libraries yet. Every hardware capability remains `unknown` until a
reviewed board provider exists. The process is designed to run as the dedicated
unprivileged `supy-core` account with no Linux capabilities and a hardened
systemd unit.

Build and test instructions are in [packaging/README.md](../packaging/README.md).
The CI workflow is
[SUPY capability service](../.github/workflows/supy-capability-service.yml).

This is source code and a build/test target, not a deployed Ubuntu Touch
package and not proof of runtime operation on a device.
