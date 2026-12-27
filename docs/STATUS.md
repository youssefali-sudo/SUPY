# SUPY Project Status

- Last updated: 2026-12-27
- Current phase: Phase 0 — Project foundation and hardware feasibility
- Repository visibility: Private
- Primary branch: main
- Integration branch: develop

## Completed in this setup

- Created the monorepo documentation and component boundaries.
- Recorded the approved SUPY Original + White Label model.
- Recorded balanced design, performance, and security as first-release priorities.
- Added an initial architecture overview, roadmap, threat model, and engineering completion checklist.
- Added contribution, security, and issue/PR templates.
- Established the phone + tablet product scope in ADR-0003.
- Added provisional Pixel 8a and Pixel Tablet reference-candidate research.
- Documented AOSP build-host requirements and device-specific binary/BSP constraints.

## Not yet implemented or verified

- No AOSP source or device image has been built.
- No device has been selected for purchase or flashed.
- No device has been qualified.
- No kernel, BSP, vendor driver, or firmware compatibility is confirmed for a SUPY build.
- No cloud service is deployed.
- No AI model is integrated.
- No security certification or independent audit has been performed.
- No OEM customer or partnership is confirmed.

## Current hardware direction

- Product scope: smartphones and tablets.
- Provisional research candidates: Pixel 8a (`akita`) and Pixel Tablet (`tangorpro`).
- These candidates use different Tensor generations and are not one shared hardware platform.
- No purchase or flashing is authorized until binary availability, exact model/revision, restoration path, build-host access, and cost are checked.
- The commercial OEM platform remains open and should be selected with a manufacturer/ODM that can provide a maintainable BSP and support commitment.

## Immediate next gate

Complete a no-purchase feasibility review:
1. Verify exact platform/kernel combinations and required vendor binaries for each candidate.
2. Confirm practical availability and total cost in the target market.
3. Identify a suitable Linux AOSP build host and budget.
4. Decide whether to proceed with emulation first or qualify one physical reference device.

## Working rule

Do not mark a capability as implemented, compatible, secure, or production-ready without reproducible evidence.
