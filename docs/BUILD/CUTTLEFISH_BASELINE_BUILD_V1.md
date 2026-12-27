# AOSP Cuttlefish baseline build

This script prepares a **generic upstream AOSP virtual-phone baseline**. It does not build SUPY product customizations, a physical-device firmware image, or a release-ready ROM.

## Selected baseline candidate

See [ADR-0005](../DECISIONS/ADR-0005-aosp-17-qpr2-baseline-candidate.md).

- Manifest URL: `https://android.googlesource.com/platform/manifest`
- Initial branch alias: `android-latest-release`
- Expected resolved release branch on 2026-12-27: `android17-qpr2-release`
- Virtual target: `aosp_cf_x86_64_only_phone-userdebug`

The alias can move. Save the resolved manifest with `repo manifest -r` and record its exact revision before building.

## Prerequisites

- A fully synchronized AOSP checkout on a supported 64-bit Linux x86_64 host.
- Host resources meeting the selected AOSP branch's current requirements. Current upstream guidance specifies at least 64 GB RAM and 400 GB free disk.
- Required packages and Repo setup for the selected branch.
- The documented target confirmed to exist in the exact pinned checkout.

## Run

From the SUPY repository:

```bash
AOSP_ROOT=/absolute/path/to/aosp bash scripts/aosp/build-cuttlefish-baseline.sh
```

The default target is:

`aosp_cf_x86_64_only_phone-userdebug`

The script does not download source, install packages, use sudo, provision cloud resources, or access signing keys. It stops if the checkout is missing or the target is changed. It invokes the AOSP build and prints SHA-256 checksums for image/archive artifacts in the expected product output directory.

## Important limitations

- This is an upstream AOSP baseline, not yet SUPY OS.
- A successful compile does not prove the image boots.
- Cuttlefish boot validation requires a compatible Linux host and virtualization support.
- The target name and output layout must be revalidated against the exact pinned AOSP branch.
- No output image is committed to this repository. Build artifacts must be stored separately with their manifest, logs, checksums, and test evidence.
- Do not flash a generic Cuttlefish image to a physical phone or tablet.

## Next milestones

1. Sync the selected AOSP manifest and save the resolved manifest revision.
2. Validate host readiness and source checkout.
3. Build this clean upstream baseline.
4. Boot it in Cuttlefish and retain logs.
5. Add the SUPY product target and branding overlays in a separate integration milestone.

## Official references

- https://source.android.com/docs/setup/about/faqs
- https://source.android.com/docs/devices/cuttlefish/get-started
- https://source.android.com/docs/setup/start/requirements
