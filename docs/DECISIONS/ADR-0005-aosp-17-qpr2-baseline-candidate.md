# ADR-0005: AOSP 17 QPR2 as the initial baseline candidate (historical)

- Status: Superseded by ADR-0006 on 2026-12-27; retained as historical AOSP baseline research
- Date: 2026-12-27
- Decision owners: SUPY project
- Related: ADR-0004, `docs/BUILD/REPRODUCIBLE_BUILD_PLAN.md`

## Historical status\n\nThis AOSP baseline candidate is no longer the active SUPY platform direction. [ADR-0006](ADR-0006-ubuntu-touch-lomiri-platform.md) adopts Ubuntu Touch + Lomiri. This document remains unchanged in substance to preserve the earlier engineering research; do not use it as an active SUPY build instruction.\n\n## Context

SUPY needs a maintained upstream AOSP release as the foundation for its first reproducible virtual baseline. The project must avoid selecting a moving development branch or relying on stale build target names.

The official AOSP documentation currently directs contributors to the `android-latest-release` manifest. As of this decision date, the AOSP site identifies its resolved release branch as `android17-qpr2-release`. The official Cuttlefish getting-started documentation identifies `aosp_cf_x86_64_only_phone-userdebug` as a virtual phone target on the latest release branch.

## Decision

Use the official AOSP manifest URL:

`https://android.googlesource.com/platform/manifest`

Initialize the first baseline checkout from:

`android-latest-release`

Treat `android17-qpr2-release` as the current expected resolved branch, not as a substitute for recording the actual manifest revision. At sync time, record the resolved manifest using `repo manifest -r`, its commit/revision metadata, sync date, Repo version, and exact build target.

Initial virtual target candidate:

`aosp_cf_x86_64_only_phone-userdebug`

This is a generic Cuttlefish virtual device, not a physical phone firmware target and not yet a SUPY-branded image.

## Why

- Follows the current official AOSP recommendation for external builds.
- Uses a release branch rather than the read-only `aosp-main` development branch.
- Starts with a documented generic virtual phone target before device-specific work.
- Keeps the manifest revision and build target auditable and reproducible.

## Constraints

- The `android-latest-release` alias can move. Every build record must preserve the resolved manifest (`repo manifest -r`) and exact source revisions.
- Do not assume this target remains available without checking the selected manifest checkout.
- Do not infer physical-device compatibility from a Cuttlefish build.
- Do not add Google Mobile Services or proprietary vendor components by assumption.
- No AOSP sync, build, emulator boot, or device qualification has been completed by accepting this ADR.

## Reconsideration triggers

Re-evaluate this decision if the official latest-release manifest moves to a newer release, if the selected Cuttlefish target is unavailable in the resolved manifest, or if SUPY's device/BSP requirements require a different supported Android branch.

## Official references

- https://source.android.com/docs/setup/about/faqs
- https://source.android.com/docs/whatsnew/site-updates
- https://source.android.com/docs/devices/cuttlefish/get-started
