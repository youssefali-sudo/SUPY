# SUPY Documentation

## Project
- [Project charter](PROJECT_CHARTER.md)
- [Roadmap](ROADMAP.md)
- [Current project status](STATUS.md)
- [Open decisions register](OPEN_DECISIONS.md)

## AOSP platform engineering
- [AOSP platform engineering index](AOSP/README.md)
- [Platform integration plan](AOSP/PLATFORM_INTEGRATION_PLAN_V1.md)
- [ADR-0004: AOSP as the SUPY OS product foundation](DECISIONS/ADR-0004-aosp-as-the-product-base.md)

## Architecture and OEM
- [System overview](ARCHITECTURE/SYSTEM_OVERVIEW.md)
- [SUPY OEM and White Label platform specification](ARCHITECTURE/SUPY_OEM_PLATFORM_SPEC_V1.md)
- [OEM configuration schema](../config/oem/oem-config.schema.json)
- [SUPY Original phone configuration example](../config/oem/examples/supy-original-phone.example.json)

## Build foundation
- [AOSP build foundation index](BUILD/README.md)
- [AOSP build host requirements](BUILD/AOSP_BUILD_HOST_REQUIREMENTS.md)
- [AOSP baseline selection gates](BUILD/AOSP_BASELINE_SELECTION.md)
- [Reproducible AOSP build plan](BUILD/REPRODUCIBLE_BUILD_PLAN.md)

## System UI and prototype
- [System UI foundation index](UI/README.md)
- [System UI foundation specification](UI/SUPY_SYSTEM_UI_FOUNDATION_V1.md)
- [Core surface requirements](UI/CORE_SURFACE_REQUIREMENTS_V1.md)
- [Machine-readable design tokens](../config/ui/design-tokens.v1.json)
- [Standalone launcher UI prototype — not the OS product](../prototypes/supy-launcher-android/README.md)

## Hardware
- [Phone and tablet reference device strategy](HARDWARE/REFERENCE_DEVICE_STRATEGY.md)
- [Per-device support manifest template](HARDWARE/DEVICE_SUPPORT_MANIFEST_TEMPLATE.md)
- [Device qualification process](HARDWARE/DEVICE_QUALIFICATION_PROCESS.md)

## Security
- [Initial threat model](SECURITY/THREAT_MODEL.md)
- [Repository security policy](../SECURITY.md)

## Engineering
- [Definition of Done](ENGINEERING/DEFINITION_OF_DONE.md)
- [Contribution guide](../CONTRIBUTING.md)

## Architecture decision records
- [ADR-0001: Branding model](DECISIONS/ADR-0001-branding-model.md)
- [ADR-0002: First-release priorities](DECISIONS/ADR-0002-first-release-priorities.md)
- [ADR-0003: Phone and tablet target](DECISIONS/ADR-0003-phone-tablet-target.md)
- [ADR-0004: AOSP product foundation](DECISIONS/ADR-0004-aosp-as-the-product-base.md)

New architecture decisions must be recorded as numbered ADRs. Accepted decisions should not be silently rewritten; supersede them with a new ADR when direction changes.
