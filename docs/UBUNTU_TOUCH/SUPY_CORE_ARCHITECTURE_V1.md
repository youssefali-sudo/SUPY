# SUPY Core architecture v1 — shared core, replaceable board support

**Status:** Initial engineering contract  
**Platform direction:** Ubuntu Touch + Lomiri  
**Date:** 2026-12-27

## 1. Objective

Build one SUPY-owned product/userland layer that can be reused across multiple supported boards. Board-specific support is isolated behind a documented provider contract and a separate board-support package (BSP).

This does not mean one binary image can boot on every board. Boot firmware, kernel, device tree, drivers, vendor firmware and power/display integration remain hardware-dependent.

UBports documents the same essential separation: most of Ubuntu Touch's root filesystem is shared, while the hardware bridge differs between Halium and mainline devices. Android-origin devices may require device- and Android-version-specific vendor components. See the official references below.

## 2. Layer model

| Layer | Owner | Reused across boards? |
|---|---|---|
| Boot firmware / bootloader | Board vendor / upstream firmware project | No |
| Kernel + device tree + drivers | Linux / board vendor / port maintainers | No |
| Hardware adaptation | Halium provider or mainline Linux interfaces | Interface shared; implementation varies |
| Ubuntu Touch base | UBports upstream | Mostly yes |
| Lomiri shell and system services | UBports upstream | Mostly yes |
| SUPY Core | SUPY project | Yes, subject to upstream API compatibility |
| SUPY UX and apps | SUPY project | Yes, adaptive to form factor |

## 3. SUPY Core modules

### 3.1 Identity and release metadata
Provides SUPY product identity, version metadata, support channel and provenance. It must not invent board identity; it reads it from the board provider or trusted OS metadata.

### 3.2 Capability registry
Normalizes capability states (unknown, unavailable, available, degraded) for display, diagnostics and feature gating. Unknown is never silently treated as available.

### 3.3 Settings integration
Provides a stable settings catalog for SUPY-owned preferences. Hardware operations remain delegated to upstream system services (for example NetworkManager or platform services), not direct writes from the UI.

### 3.4 Localization and adaptive experience
Defines Arabic RTL and English LTR behavior, scalable typography, phone/tablet layouts, keyboard/navigation accessibility and reduced-motion behavior.

### 3.5 Security and update integration
Consumes upstream security controls and update mechanisms. SUPY Core must not bypass AppArmor, permission prompts, package verification, update signatures or recovery safeguards.

### 3.6 Diagnostics and provenance
Reports OS version, core contract version, board profile identity, kernel release, provider ABI and known capability status. It must not collect personal content or transmit diagnostics without explicit consent.

## 4. Board-provider contract

The first C ABI is defined in core/include/supy/platform/provider_v1.h.

The provider may:
- Report board identity and architecture.
- Report the state of a known capability identifier.
- Return bounded errors when data is unavailable.

The provider may not:
- Execute arbitrary shell commands on behalf of the core.
- Perform unrestricted privileged actions.
- Modify bootloader, partitions or firmware.
- Bypass upstream authorization and confinement.

The contract is intentionally narrow. Actual hardware control remains in the kernel, device services and trusted Ubuntu Touch components.

## 5. Board profile and qualification

Each board gets a separate profile based on config/platform/board-profile.template.json. A profile must identify:
- Exact board vendor, model, architecture and form factor.
- Boot chain and firmware provenance.
- Kernel family, version and source.
- Mainline or Halium hardware path.
- Capability status and evidence links.

A profile is template, candidate or qualified. The validator checks structure only. Qualified additionally requires concrete values and evidence, but a human engineering review and actual build/boot/test reports remain mandatory.

## 6. Build strategy

1. Keep SUPY Core source and metadata independent of any one board.
2. Pin Ubuntu Touch/Lomiri upstream revisions in a reproducible manifest.
3. Build the shared userland layer against the pinned upstream baseline.
4. Build a separate BSP/port for each declared board.
5. Combine the shared rootfs and board-specific boot/hardware pieces through the supported UBports porting method.
6. Run static checks first; do not call a source tree or CI metadata test a bootable image.
7. Require a real build host and a physical or otherwise officially supported test target before release qualification.

## 7. Current deliverables and remaining work

- [x] Shared-core architecture boundary.
- [x] Versioned provider ABI header.
- [x] Board profile template.
- [x] Structural profile validator and tests.
- [x] CI workflow for contract checks.
- [x] Initial read-only capability registry service source.
- [x] Read-only D-Bus API contract and systemd/D-Bus activation templates.
- [x] CMake build target and automated registry tests.
- [ ] Reviewed board-provider loading and real hardware capability reporting.
- [ ] Ubuntu Touch package integration and target-system validation.
- [ ] Pinned upstream source manifest and build integration.
- [ ] One real BSP contributed or built by a qualified partner.
- [ ] Boot, hardware, recovery and security evidence.

## 8. Official technical references

- UBports porting introduction: https://docs.ubports.com/en/latest/porting/introduction/Intro.html
- UBports kernel and hardware abstraction: https://docs.ubports.com/en/latest/systemdev/kernel-hal.html
- UBports architecture: https://ubports.com/architecture
- UBports Core UT OS overview: https://ubports.com/projects/core-ut-os-54

## 9. Engineering truth

SUPY Core is being designed to be board-independent. SUPY OS as a complete bootable product still requires a supported board port. The repository currently contains the contracts and validation scaffolding, not a compiled runtime or bootable system image.


## 10. Initial runtime service implementation (v0.1.0)

The first source implementation lives in `core/src/capability_service/`.
It exposes the `org.supy.Core1` system-bus interface at
`/org/supy/Core1` with read-only methods for service version, a JSON snapshot,
and an individual capability state.

The initial service reads bounded device-tree model metadata where present and
the kernel/architecture strings exposed by Qt. It does not load a board-provider
shared library yet. All 14 hardware capabilities therefore remain
`unknown`; the service deliberately does not infer camera, touch, radio,
display, or other support from a model name.

The systemd template runs as the dedicated unprivileged `supy-core` account,
has an empty Linux capability set, and enables filesystem/kernel hardening.
The D-Bus policy permits the service account to own its name and clients to call
its read-only interface. Packaging notes describe the account and install
requirements.

Build/test entry point: `cmake -S core -B build -DBUILD_TESTING=ON`, followed
by `cmake --build build` and `ctest --test-dir build --output-on-failure`.
GitHub Actions validates compilation and registry behavior.

**Evidence boundary:** a successful CI build/test proves the source compiles and
the registry contract tests pass. It does not prove the service has been
installed on Ubuntu Touch, activated by the target's system D-Bus, or tested
against real board hardware.


## 11. Secure IPC milestone — phase 1: D-Bus peer identity

- The read-only Core D-Bus adaptor exposes GetPeerIdentityJson().
- The service obtains the caller's unique D-Bus name from the current message and resolves its Unix UID through the system bus daemon (Qt DBus serviceUid lookup).
- Missing D-Bus context, malformed sender identity, unavailable bus credentials, and UID lookup errors return an unauthenticated result.
- The D-Bus system policy grants only the five explicitly named read-only methods to clients; service-name ownership remains restricted to the dedicated supy-core account.
- This authenticates the bus peer's Unix credential identity at the system-bus boundary. It does not prove which app binary is running, authenticate the human user, or grant access to privileged device resources.

## 12. Secure IPC milestone — phase 2: policy boundary and regression contract

- The policy test parses the installed D-Bus XML and verifies the service owner and exact default method allowlist.
- Peer UID is identity evidence only; consumers must map it to an OS-managed app identity and independently apply SUPY-TRUST/1 plus SUPY-PERM/1 before protected operations.
- Resource services must independently verify the actual D-Bus sender/UID and enforce authorization locally. They must not trust caller-supplied app IDs, UIDs, or an unbound broker boolean.
- No mutating method, telephony action, SMS sender, file broker, or privileged command is exposed by this Core service.
- CI compiles the Qt service and runs the D-Bus policy contract test. Runtime D-Bus integration and device validation remain outstanding.
