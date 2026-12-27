# SUPY AOSP Platform Integration Plan v1

## Product definition

SUPY OS is a complete AOSP-derived Android operating system with its own product identity and integrated system experience. It is not an app installed on top of another Android distribution.

## Platform layers

| Layer | Responsibility | Integration approach |
|---|---|---|
| AOSP base | Android framework, runtime, core services, build system | Track a reviewed upstream baseline |
| SUPY product | Product identity, overlays, product configuration, defaults | Dedicated SUPY product target and configuration |
| SUPY SystemUI | Status/navigation surfaces, notifications, quick settings, lock-screen integration | Platform-integrated SystemUI changes; preserve privileged security boundaries |
| SUPY Settings | System settings experience and supported device controls | Platform Settings integration with tested preference contracts |
| SUPY services | SUPY-specific local services and optional cloud clients | Least privilege, explicit permissions, offline-safe behavior |
| Device adaptation | Kernel, device tree, HAL, vendor interface, firmware | Separate manifest and qualification per exact device model/revision |
| Release engineering | Signing, OTA, recovery, rollback, provenance | Reproducible and auditable release pipeline |

## Milestone sequence

### A0 — Repository and upstream policy
- Record AOSP decision and product boundaries.
- Define upstream tracking, patch ownership, license review, and source provenance.
- Keep proprietary blobs and signing material outside public source control.

### A1 — Build environment
- Provision a supported Linux host with storage, RAM, CPU, and network capacity appropriate to the chosen AOSP branch.
- Pin toolchain and build dependencies where supported.
- Record host image, package inventory, disk layout, and build logs.
- Do not assume a standard GitHub-hosted CI runner can complete a full AOSP build.

### A2 — Unmodified baseline
- Select a supported virtual AOSP target after baseline review.
- Sync source using the official manifest and repo workflow.
- Build the unmodified target.
- Boot it in the matching emulator.
- Save build identifiers, logs, and test evidence.

### A3 — SUPY product target
- Add SUPY product configuration, product identity, overlays, and default resource configuration.
- Build and boot the image again.
- Verify that the SUPY product identity is present in the actual image, not only in documentation.

### A4 — First platform feature
- Choose one low-risk, clearly scoped system integration.
- Implement it in the correct AOSP platform layer.
- Add tests and document affected framework/SystemUI interfaces.
- Build and boot the image; retain logs and regression results.

### A5 — System experience integration
- Integrate SystemUI, Settings, lock-screen and notification experience in controlled increments.
- Preserve Android permission, keyguard, trusted UI, and privileged-service boundaries.
- Test phone and tablet layout classes separately.

### A6 — Device enablement
- Choose one exact model and hardware revision only after kernel/BSP, vendor binaries, firmware, unlockability, restore path, and legal redistribution constraints are verified.
- Maintain a device support manifest.
- Do not generalize results from one device to another.

### A7 — Release readiness
- Define release signing and key custody.
- Implement OTA, recovery, rollback, update failure handling, and security patch process.
- Complete compatibility, stability, privacy, security, and battery testing.
- Only then consider a limited pilot.

## Evidence required for milestone completion

Each milestone must include:
- Exact source revision and manifest revision.
- Build host and toolchain details.
- Build command and exit result.
- Artifact identifiers and cryptographic hashes.
- Boot/test logs and known limitations.
- Review record and next blocking issue.

## Current state

This document is a plan. No AOSP source sync, system image build, emulator boot, physical-device flash, or SUPY platform feature integration is claimed by this document.
