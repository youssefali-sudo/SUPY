# SUPY Project Status

- Last updated: 2026-12-27
- Current phase: Phase 0 — Project foundation and hardware feasibility
- Repository visibility: Private
- Primary branch: main
- Integration branch: develop

## Completed documentation and planning

- Created the monorepo documentation and component boundaries.
- Recorded the SUPY Original + White Label product direction.
- Recorded balanced design, performance, and security as first-release priorities.
- Added the architecture overview, roadmap, initial threat model, and engineering completion checklist.
- Added contribution, security, and issue/PR templates.
- Established the phone + tablet product scope in ADR-0003.
- Added provisional Pixel 8a and Pixel Tablet reference-candidate research.
- Documented AOSP build-host requirements and device-specific binary/BSP constraints.
- Added SUPY OEM and White Label platform specification.
- Added a versioned declarative OEM configuration JSON Schema and a SUPY Original example.
- Added per-device support manifest and device qualification process templates.
- Added a Python OEM configuration validator, schema-boundary unit tests, pinned development dependency, and a GitHub Actions validation workflow.
- Added AOSP build-foundation documents covering host requirements, baseline selection gates, and the reproducible build lifecycle.

## Verified automation

- GitHub Actions workflow: SUPY OEM configuration validation.
- Latest inspected run: successful.
- OEM example JSON Schema validation: passed.
- OEM schema unit tests: passed.
- Run record: https://github.com/youssefali-sudo/SUPY/actions/runs/52158898823

## Implementation and verification status

- The OEM configuration contract and validator are committed; this is tooling for configuration data, not an Android OS implementation.
- AOSP build planning is documented, but no build host has been provisioned or validated.
- No AOSP source checkout or device image has been built.
- No device has been selected for purchase or flashed.
- No device has been qualified.
- No kernel, BSP, vendor driver, or firmware compatibility is confirmed for a SUPY build.
- No SUPY system UI or Android framework modification has been implemented.
- No cloud service is deployed.
- No AI model is integrated.
- No security certification or independent audit has been performed.
- No OEM customer or partnership is confirmed.

## Current hardware direction

- Product scope: smartphones and tablets.
- Provisional research candidates: Pixel 8a (akita) and Pixel Tablet (tangorpro).
- These candidates use different Tensor generations and are not one shared hardware platform.
- No purchase or flashing is authorized until binary availability, exact model/revision, restoration path, build-host access, and cost are checked.
- The commercial OEM platform remains open and should be selected with a manufacturer/ODM that can provide a maintainable BSP and support commitment.

## Current phase 0 exit blockers

1. Complete no-purchase verification of exact platform/kernel combinations and required vendor binaries.
2. Confirm practical availability and total cost of candidate hardware in the target market.
3. Identify a suitable Linux AOSP build host and budget.
4. Decide whether to proceed with emulation first or qualify one physical reference device.
5. Review and approve the current architecture, OEM configuration boundaries, and open decision register.

## Remaining roadmap

- Phase 1 — Feasibility and reference platform: not started; blocked on phase 0 hardware/build-host decisions.
- Phase 2 — SUPY OS foundation: not started.
- Phase 3 — SUPY CLOUD foundation: not started.
- Phase 4 — SUPY BRAIN and first-party apps: not started.
- Phase 5 — OEM readiness: specification and initial config-validation tooling started; integration, signing, OTA, and qualification not started.
- Phase 6 — Commercial pilot: not started; no partner confirmed.

## Working rule

Do not mark a capability as implemented, compatible, secure, certified, or production-ready without reproducible evidence and an accountable review.
