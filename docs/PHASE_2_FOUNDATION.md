# SUPY OS — Phase 2 Foundation Plan

- Status: **In progress — specification and design work**
- Date: 2026-12-27
- Product scope: Smartphones and tablets
- Commercial model: SUPY Original + authorized White Label
- Release priority: Balanced design, performance, and security

## 1. Phase objective

Establish the shared SUPY OS platform foundation for smartphones and tablets. This phase covers the system experience, interaction model, platform integration requirements, update/recovery design, and measurable performance and security criteria.

This document authorizes specification and implementation planning. It does **not** claim that a bootable build, hardware compatibility, or production readiness has been achieved.

## 2. Entry conditions and hardware gate

The approved target category is **both smartphones and tablets**. This is a product-scope decision, not a completed hardware qualification.

Before device-specific integration or claims of support, select:
- One exact smartphone model and hardware revision.
- One exact tablet model and hardware revision.
- SoC and board identifiers.
- Vendor BSP availability and redistribution/use terms.
- Kernel source, configuration, drivers, firmware, HAL and vendor interface availability.
- Bootloader unlock and verified-boot constraints.
- Display, touch, audio, camera, Wi-Fi, Bluetooth, cellular, sensors, charging and power-management support.
- OEM/vendor support contact and security-update policy.

**Gate:** Do not claim either device is supported until required sources and legal rights are verified, a reproducible build is produced, and the build boots and passes critical hardware tests on the physical device.

## 3. Shared platform architecture

Maintain one common platform with explicit device/product configurations:

- Shared platform services and system policies.
- Shared design tokens, typography, icons, motion principles and accessibility rules.
- Responsive/adaptive layouts for compact and expanded window sizes.
- Phone-specific navigation and one-handed interaction.
- Tablet-specific multi-column layouts, taskbar/desktop workflows and keyboard/mouse support where supported by the base platform.
- Per-device configuration for display density, cutouts, refresh rate, memory class, radios, sensors and power behavior.
- OEM branding profiles separated from security-critical configuration.

Do not fork the operating system for each screen size. Use validated configuration and adaptive UI rules.

## 4. SUPY Experience workstreams

### 4.1 Design system
Specify:
- Color roles and light/dark themes.
- Typography, Arabic RTL and multilingual layout behavior.
- Spacing, shape, elevation and icon rules.
- Motion duration, easing, reduced-motion behavior and animation budgets.
- Accessibility contrast, touch targets, screen-reader semantics and scalable text.

Visual inspiration may inform quality goals, but SUPY must use original assets, interaction details and brand identity rather than copying proprietary interfaces.

### 4.2 Core system surfaces
Design and implement in controlled increments:
- Boot and first-run experience.
- Lock screen and authentication handoff.
- Home screen, launcher and app drawer.
- Quick settings and notification shade.
- Settings and privacy controls.
- Volume, power and system dialogs.
- Recents, split-screen and supported floating-window behavior.
- Tablet taskbar and desktop-style workflow, subject to AOSP/device capabilities.

### 4.3 Application lifecycle and multitasking
Define:
- Activity/task lifecycle behavior.
- Rotation, resize and configuration-change handling.
- Multi-window constraints and app compatibility.
- Memory pressure and background process policy.
- Accessibility and keyboard navigation.
- Failure recovery when an app crashes or a window cannot be resized.

Do not promise unrestricted desktop-style windows on hardware or framework versions that do not support them reliably.

## 5. Security and update foundation

Specify before production integration:
- Verified Boot chain and bootloader state requirements.
- SELinux enforcing policy; no production permissive mode.
- Least-privilege system service design.
- Permission and privacy indicators for sensitive sensors.
- Secure update metadata, package verification and signing-key custody.
- Anti-rollback strategy and recovery behavior.
- Update interruption and low-storage handling.
- Vulnerability response and supported security-maintenance window.
- Separation of OEM branding configuration from security policy.

Production signing keys and private certificates must never be committed to this repository. Define offline or hardware-backed custody and controlled release access.

## 6. Performance and power qualification

Do not set arbitrary universal thresholds before the reference devices are known. Establish baselines per device and define budgets for:
- Cold and warm boot.
- Launcher and system-surface responsiveness.
- App launch and task switching.
- Memory use at idle and under multitasking.
- CPU/GPU load and thermal behavior.
- Battery drain at idle, active use and standby.
- Storage footprint and update size.
- Animation smoothness under defined workloads.

Record device model, build fingerprint, test conditions, tools, repetitions, raw results and regressions. Compare against the device's stock software where legally and technically possible.

## 7. Test strategy

Required test layers:
1. Static analysis, formatting and unit tests.
2. Framework/service integration tests.
3. UI automation and accessibility checks.
4. Compatibility tests for rotation, density, locale, RTL and window sizes.
5. Security tests for permissions, SELinux, update verification and recovery.
6. Physical-device tests for display, touch, audio, camera, connectivity, sensors, charging and sleep/wake.
7. Performance, thermal and battery tests.
8. Upgrade, rollback/recovery and interrupted-update tests.

A passing emulator test is not evidence of physical hardware compatibility.

## 8. Phase 2 deliverables

- Approved SUPY design-system specification.
- Phone and tablet interaction specifications.
- Adaptive layout and window-management specification.
- System-surface implementation plan.
- Update and recovery security specification.
- Accessibility and RTL test plan.
- Device-tier performance budget template.
- Hardware qualification matrix for the selected phone and tablet.
- Test evidence and known-issues register.

## 9. Exit criteria

Phase 2 is complete only when:
- Critical user flows pass on both selected physical reference devices.
- Phone and tablet layouts meet their approved adaptive behavior.
- Accessibility and RTL checks pass for supported languages.
- Performance and battery measurements meet device-specific approved budgets.
- Update and recovery flows are verified.
- No unresolved critical security findings remain.
- Known limitations and test evidence are documented.
- A reviewed build and reproducible build instructions are available.

## 10. Explicitly out of scope for this phase

- Claiming support for all Android phones or tablets.
- Replacing or rewriting the Linux kernel.
- Shipping SUPY CLOUD as a production service.
- Granting SUPY BRAIN unrestricted system privileges.
- Claiming Google Mobile Services compatibility without the required commercial and certification path.
- Treating mockups, emulator screenshots or successful compilation as proof of a working operating system.

## 11. Immediate next actions

1. Complete the phone and tablet reference-device qualification matrix.
2. Approve the SUPY design-system tokens and interaction principles.
3. Choose the AOSP baseline only after hardware/BSP compatibility and support-window review.
4. Define the first vertical slice and its test evidence.
5. Implement behind reviewed changes and keep `main` stable.
