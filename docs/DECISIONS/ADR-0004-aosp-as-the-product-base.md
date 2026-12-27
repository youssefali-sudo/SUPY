# ADR-0004: Android AOSP as the SUPY OS product foundation (historical)

- Status: Superseded by ADR-0006 on 2026-12-27; retained as historical decision
- Date: 2026-12-27
- Decision owners: SUPY project

## Historical status\n\nThis decision records the original AOSP product direction. It was superseded by [ADR-0006](ADR-0006-ubuntu-touch-lomiri-platform.md), which adopts Ubuntu Touch + Lomiri as the active platform direction. This record is preserved to retain the decision history; its technical contents are not current implementation instructions.\n\n## Context

SUPY OS is intended to be a complete Android-based operating system for phones and tablets, not an Android application, launcher-only product, or visual mockup. Reimplementing a modern mobile operating system and hardware enablement stack from zero is not a practical first-product path.

## Decision

1. Use Android Open Source Project (AOSP) as the operating-system source foundation.
2. Build SUPY as a distinct product layer integrated into the Android platform: SystemUI, Settings, framework integrations, platform configuration, first-party services, branding, and device-specific integration.
3. Keep a shared SUPY product core with explicit per-device adaptation for kernel, device tree, HAL, vendor interface, firmware, and proprietary vendor components where legally available.
4. Treat the existing Kotlin launcher as a standalone UI prototype only. It is not the SUPY OS product and is not evidence of a custom ROM.
5. Start platform validation with a supported AOSP virtual target where practical, then qualify one physical reference device before claiming phone or tablet compatibility.
6. Do not select an Android release baseline until its security support, source availability, build requirements, target-device support, vendor binary availability, and licensing are reviewed.
7. Do not claim GMS availability, device compatibility, security certification, OTA readiness, or production readiness without the relevant agreements and test evidence.

## Consequences

- The primary engineering work moves from app-only development to AOSP source, platform configuration, system components, build/release engineering, and device qualification.
- AOSP builds require a suitable Linux build host, substantial storage and memory, and reproducible build automation. GitHub Actions may validate smaller tools and documentation but should not be assumed to be a practical full AOSP build host.
- The project must preserve upstream license notices and comply with the licenses for AOSP and every imported component.
- Hardware-specific code and proprietary binaries must not be committed unless redistribution rights are confirmed.
- The launcher prototype may remain useful for UI exploration, but it is not the release artifact.

## Acceptance criteria for the first real platform milestone

- A documented and reviewed AOSP baseline and build environment.
- A reproducible successful build of a supported AOSP virtual target.
- A booted image with recorded build identifiers and logs.
- A first SUPY platform integration change built into that image.
- Clear separation between verified virtual-target support and any unqualified physical hardware.

## Out of scope

- Writing a new kernel or replacing Android's core architecture.
- Claiming support for arbitrary phones or tablets.
- Shipping a commercial image before device, security, licensing, signing, update, and recovery requirements are met.
