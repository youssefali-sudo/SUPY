# SUPY Reproducible AOSP Build Plan

**Status:** Planned; no AOSP source checkout or system image has been produced.

## Goals

- Make the selected AOSP source revision and build environment traceable.
- Keep SUPY product customizations separate from upstream source history.
- Produce repeatable, auditable build artifacts.
- Avoid storing secrets or proprietary vendor material in Git.
- Distinguish generic virtual-target builds from qualified phone/tablet builds.

## Repository strategy

SUPY remains the product and engineering monorepo. The full AOSP source tree should be checked out separately using Repo; it should not be copied into this repository.

- SUPY repository: product specs, build metadata, SUPY-owned source, tests, CI definitions, release records.
- AOSP checkout: upstream projects managed by Repo and a pinned manifest revision.
- Device integration workspace: device-specific tree, kernel sources, HAL integration, and legally obtained vendor components.
- Artifact store: build outputs, checksums, test reports, and release bundles with controlled retention.

## B0 — Baseline inputs locked

- [x] Record AOSP 17 QPR2 as the initial baseline candidate in ADR-0005.
- [x] Record official manifest URL and moving branch alias.
- [x] Record the current generic Cuttlefish target candidate.
- [ ] Sync the manifest and record the resolved manifest revision.
- [ ] Record the exact build host image, package set, and Repo version.
- [ ] Confirm whether the first build host and target are practically available.

## B1 — Source acquisition

- [ ] Initialize Repo using the official AOSP instructions and the branch alias in ADR-0005.
- [ ] Sync the selected branch.
- [ ] Save the resolved manifest (`repo manifest -r`) as a build input artifact.
- [ ] Record source revision and checksums.
- [ ] Verify the checkout is clean before applying SUPY changes.

## B2 — Generic virtual baseline

Initial candidate target:

`aosp_cf_x86_64_only_phone-userdebug`

This is a virtual Cuttlefish phone target, not a physical handset firmware target. Reconfirm that the product and release configuration exist in the exact pinned branch before starting the build.

- [ ] Build without SUPY modifications first.
- [ ] Preserve build logs, target name, manifest, and output checksums.
- [ ] Boot/test the resulting virtual image using the matching Cuttlefish host package and KVM-capable environment.
- [ ] Mark this result as generic AOSP validation only.

## B3 — SUPY product integration

- [ ] Add SUPY-owned product configuration, product identity, overlays, and default resource configuration in isolated source-controlled directories.
- [ ] Use Runtime Resource Overlays (RRO) only where appropriate and documented.
- [ ] Keep framework modifications minimal, reviewed, and separately tracked.
- [ ] Add automated tests for each SUPY-owned component.
- [ ] Rebuild and compare artifacts against the clean baseline.

## B4 — First system-surface integration

- [ ] Select one low-risk, clearly scoped platform surface.
- [ ] Integrate through the correct AOSP platform module and privileged boundary.
- [ ] Preserve permission, keyguard, trusted UI, and privileged-service boundaries.
- [ ] Add tests, build the image, boot it, and retain regression logs.

## B5 — Physical device integration

- [ ] Select one exact phone/tablet model and hardware revision.
- [ ] Obtain supported BSP, kernel/device tree, HALs, firmware, and vendor components with valid rights.
- [ ] Integrate device-specific configuration outside the shared SUPY core where possible.
- [ ] Build the device target and record all proprietary inputs by version/hash without publishing restricted binaries.
- [ ] Boot on the exact device and execute the qualification process.

## B6 — Release engineering

- [ ] Establish release signing in a protected environment.
- [ ] Verify Verified Boot/AVB integration and rollback protections for the target.
- [ ] Define OTA package generation, signing, staged rollout, rollback, and recovery.
- [ ] Run CTS/VTS and SUPY qualification tests as applicable.
- [ ] Publish a release manifest, SBOM, checksums, known issues, and support window.

## Build record template

Each build record must include:
- SUPY commit SHA.
- AOSP manifest URL, branch, resolved manifest revision, and sync date.
- Device/virtual target and build variant.
- Build host image and tool versions.
- Vendor/BSP input versions and provenance (if applicable).
- Build command and exit status.
- Test results and log references.
- Artifact names, sizes, and SHA-256 checksums.
- Known limitations and approval status.

## Security and integrity rules

- Never commit release signing keys, private credentials, or secrets.
- Never fetch or redistribute vendor binaries without confirming the applicable license and source.
- Do not call a build reproducible until independent clean builds have been compared under a defined reproducibility policy.
- Do not claim a physical device is supported until it passes the device qualification gates.
- Do not label a generic virtual image as a phone/tablet firmware release.

## Upstream references

- https://source.android.com/docs/setup/about/faqs
- https://source.android.com/docs/setup/start/requirements
- https://source.android.com/docs/setup/build/building
- https://source.android.com/docs/devices/cuttlefish/get-started
