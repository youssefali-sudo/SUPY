# SUPY AOSP Baseline Selection

**Status:** Not approved for production. Android 17 is a candidate baseline for evaluation, not a final device commitment.

## Upstream starting point

As of the current review, AOSP documentation directs developers to the android-latest-release manifest, which resolves to the latest release branch (currently documented as android17-release). The branch name and current release state must be rechecked at the time a build is initialized.

References:
- https://source.android.com/docs/whatsnew/site-updates
- https://source.android.com/docs/setup/download
- https://source.android.com/docs/setup/reference/build-numbers

## Selection rule

SUPY must not select an Android version based only on being the newest. The production baseline is the newest branch that satisfies all of the following for the chosen reference device family:

1. AOSP branch is available and its release/build identifiers are pinned.
2. Device vendor provides a compatible and maintainable BSP for that Android release.
3. Required kernel source, defconfig, toolchain, device tree, HALs, firmware, and vendor interfaces are available under valid licenses.
4. Security update and maintenance ownership are defined.
5. Required Google Mobile Services, if any, have a separate lawful licensing/certification path. AOSP availability does not grant GMS rights.
6. The target can pass SUPY's build, boot, hardware, compatibility, security, and OTA qualification gates.
7. The baseline has an upgrade path and a documented end-of-support policy.

## Candidate evaluation matrix

| Candidate | Current evidence | Decision |
|---|---|---|
| android17-release / android-latest-release | Current upstream starting point in AOSP documentation | Evaluate; not approved |
| Earlier supported release branch | May have better vendor BSP availability for a particular device | Evaluate only with device/vendor evidence |
| Device-specific vendor branch | Compatibility depends on exact model, revision, and vendor release | Required input before device approval |

## Required evidence before approval

- Exact device manufacturer, model number, hardware revision, and regional variant.
- Official vendor statement or source package showing the supported Android baseline.
- Kernel source and build instructions matching that baseline.
- Device tree and proprietary component availability/licensing.
- Security patch maintenance commitment.
- Build reproducibility record and successful device qualification evidence.

## Current decision

No production AOSP baseline and no reference phone/tablet have been approved. The previously discussed Pixel 8a and Pixel Tablet remain research candidates only; they are not a unified hardware platform and must not be treated as selected devices.

The first virtual build, if undertaken, validates the generic build process only. It does not settle the production baseline or prove physical device support.