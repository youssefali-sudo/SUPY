# SUPY AOSP Platform Engineering

This is the primary engineering workstream for the SUPY OS product. SUPY OS is an AOSP-based operating system, not a launcher APK.

## Scope

- AOSP source baseline and manifest strategy.
- Reproducible Linux build environment.
- Virtual-target bring-up and build verification.
- SUPY platform configuration and product makefiles.
- SystemUI and Settings integration.
- Framework, permission, boot, update, and security integration.
- Device-specific kernel, device tree, HAL, vendor interface, and firmware qualification.
- Release signing, OTA, recovery, and rollback engineering.

## First milestones

1. Freeze the product architecture and AOSP decision in ADR-0004.
2. Use ADR-0005's Android 17 QPR2 baseline candidate and record the resolved manifest revision at sync time.
3. Run the read-only host preflight and identify a suitable Linux build host.
4. Build and boot an unmodified supported AOSP virtual target.
5. Add the first SUPY product configuration and verify it in a new image.
6. Integrate one small, reviewable SUPY platform change.
7. Qualify a physical reference device only after its complete BSP/vendor and recovery path is confirmed.

## Host preflight

Run `bash scripts/aosp/preflight.sh` from the SUPY repository. It checks basic host prerequisites without installing packages, downloading AOSP source, changing system settings, or provisioning paid resources.

See [AOSP host tools](../../scripts/aosp/README.md) and [host requirements](../BUILD/AOSP_BUILD_HOST_REQUIREMENTS.md).

## Important boundaries

- A successful launcher build is not an OS build.
- A successful AOSP emulator build is not proof of physical phone/tablet compatibility.
- AOSP source does not automatically include Google Mobile Services.
- Do not publish private signing keys, credentials, or unlicensed vendor binaries.
- Keep upstream notices and comply with the applicable open-source licenses.

## Related documents

- [ADR-0004: AOSP as the SUPY OS product foundation](../DECISIONS/ADR-0004-aosp-as-the-product-base.md)
- [ADR-0005: AOSP 17 QPR2 baseline candidate](../DECISIONS/ADR-0005-aosp-17-qpr2-baseline-candidate.md)
- [AOSP build foundation](../BUILD/README.md)
- [System UI requirements](../UI/README.md)
- [SUPY SystemUI + Launcher3 platform integration contract](./SUPY_SYSTEMUI_LAUNCHER3_PLATFORM_INTEGRATION_V1.md)
- [Hardware qualification](../HARDWARE/README.md)
- [Current status](../STATUS.md)
