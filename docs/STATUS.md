# SUPY Project Status

- Last updated: 2026-12-28
- Product direction: SUPY OS is a SUPY-branded Ubuntu Touch + Lomiri-based mobile operating system for phones and tablets.
- Current phase: Phase 0 — Ubuntu Touch platform transition and device feasibility
- Active engineering workstream: Ubuntu Touch + Lomiri architecture, exact-device feasibility, and upstream baseline planning
- Repository visibility: Public (verified through GitHub repository metadata on 2026-12-28)
- Primary branch: main
- Integration branch: develop

## Accepted product decisions
- SUPY Original is the primary product identity, with a controlled White Label offering for OEM customers.
- First-release priorities remain a balance of design, performance, and security.
- SUPY targets phones and tablets.
- Ubuntu Touch + Lomiri is the active upstream platform direction (ADR-0006).
- AOSP ADRs and engineering artifacts are preserved as historical work; they are no longer the active product-platform direction.
- SUPY is a complete mobile OS product layer, not a launcher-only app or APK.
- Ubuntu Touch hardware support remains device-specific; Halium ports can still depend on Android-derived kernels and vendor components.
- The existing native launcher is a UI prototype only, not the SUPY OS product.
- No Ubuntu Touch device or physical reference device is approved yet.

## Platform transition — 2026-12-27

- Accepted ADR-0006: Ubuntu Touch + Lomiri is now the active SUPY OS platform direction.
- Added `docs/UBUNTU_TOUCH/MIGRATION_PLAN_V1.md` with phased architecture, device feasibility, upstream baseline, SUPY product layer, security/update, and release gates.
- Updated the root README to describe the new active platform and link to the migration plan.
- Existing AOSP scripts, tests, Android product fragments, architecture diagrams and ADRs are retained. They are not silently reclassified as Ubuntu Touch implementation.
- ADR-0004 and ADR-0005 are being marked as superseded historical decisions; their technical records remain intact.
- No Ubuntu Touch source has been synced, no SUPY image has been built or booted, and no device has been modified.

## Completed documentation and tooling
- Created the monorepo documentation and component boundaries.
- Recorded the SUPY Original + White Label product direction and first-release priorities.
- Added the architecture overview, roadmap, initial threat model, and engineering completion checklist.
- Established the phone + tablet product scope in ADR-0003.
- Added provisional Pixel 8a and Pixel Tablet reference-candidate research.
- Documented AOSP build-host requirements and device-specific binary/BSP constraints.
- Added SUPY OEM and White Label platform specification.
- Added a versioned declarative OEM configuration JSON Schema and SUPY Original example.
- Added a Python OEM configuration validator, schema-boundary unit tests, pinned development dependency, and GitHub Actions validation workflow.
- Added AOSP build-foundation documents covering host requirements, baseline selection gates, and reproducible build lifecycle.
- Added a guarded AOSP source-sync script and runbook for the Android 17 QPR2 candidate branch. The script defaults to dry-run, checks Linux/x86_64, 64 GiB RAM, 400 GiB free disk and the official repo launcher, refuses non-empty checkout paths, and records a resolved manifest lock after a successful sync. It has not been executed.
- Added SUPY System UI foundation specification, core surface requirements, and machine-readable v1 design tokens.
- Accepted ADR-0004 to make AOSP the actual SUPY OS product foundation.
- Added the AOSP platform engineering index and staged platform integration plan.
- Added a read-only AOSP host preflight script; it checks host prerequisites without installing software, downloading source, or provisioning resources.
- Added a guarded build script and runbook for a generic upstream AOSP Cuttlefish baseline. This is preparation only: no AOSP source checkout, host validation, image build, or Cuttlefish boot has occurred.
- Added the initial SUPY brand asset package: vector symbol/wordmark, monochrome mark, app-icon and boot-logo artwork, brand guide, and versioned identity tokens.
- Prepared Android adaptive-icon XML, vector foreground, color/string resources, and a platform branding integration contract. Added an AOSP RRO integration contract and a validator/test suite that checks Android color/string resources against the versioned brand tokens. These are source resources only; they are not yet compiled or integrated into an AOSP product.
- Added a security program index, proposed platform security baseline, initial threat model, release security gates, and incident-response procedure.
- Added a least-privilege GitHub Actions security workflow for repository secret scanning (Gitleaks) and Python development-dependency auditing (pip-audit). The earlier security run was cancelled before results were produced; concurrency is now configured to queue scans rather than cancel them on newer pushes. A completed scan and findings are still pending verification.
- Added the first SUPY-owned Android product-property fragment under device/supy/common, restricted to the ro.supy.* namespace.
- Added a shared SUPY Original product identity fragment setting brand, manufacturer, and model; it deliberately leaves target name, device, board, kernel, and vendor integration to a verified target-specific layer.
- Added a dedicated device/product configuration guide plus a strict validator and unit tests for the shared identity fragment. Wired these checks into the free platform-config CI workflow for push and pull-request changes.
- Added the SUPY Settings v1 Arabic-first information architecture and machine-readable catalog for network, display, sound, privacy, security, apps, and system/update categories.
- Added the native About SUPY Settings integration contract: read-only identity metadata, authoritative Android version/build/patch sources, privacy boundaries, localization, adaptive layout, and evidence gates. This remains a specification pending the AOSP source checkout.
- Added a catalog validator and unit tests that reject duplicate IDs, unknown operations, and unsafe ownership of critical settings.
- Extended the free platform CI workflow to validate the Settings catalog and run its tests alongside product-property checks.
- Added a Python validator and unit tests for duplicate, unreviewed, malformed, missing, and non-SUPY properties.
- Added a free GitHub Actions workflow to validate SUPY product-property, shared product identity, Settings catalog, and Android brand-resource consistency. Platform configuration run #8 completed successfully: https://github.com/youssefali-sudo/SUPY/actions/runs/52167219070.
- Documented the property fragment's integration gate; it is not yet included by an AOSP product makefile.

- Added SUPY SystemUI + Launcher3 native platform integration contract covering component ownership, app-icon fidelity, RRO constraints, phone/tablet behavior, security invariants, implementation gates, and regression matrix; this is a specification only and does not claim AOSP source integration.
- Added the SUPY Launcher3 v1 experience specification for phone/tablet workspace behavior, app identity, widgets, shortcuts, folders, search, visual system, accessibility, performance, and implementation acceptance evidence.
- Added a machine-readable Launcher3 platform integration contract covering platform-owned app discovery/launch, adaptive app identity, folders, widgets, shortcuts, phone/tablet workspace behavior, RTL/LTR, accessibility, performance, and managed-profile isolation. Added a Python validator and eight policy tests; wired them into the free platform-config workflow for both push and pull-request path filters. This remains an engineering contract, not a Launcher3 source patch.
- Added a read-only Launcher3 AOSP source inventory tool and runbook. It requires the resolved manifest lock produced by source sync, verifies the exact Launcher3 project entry and source files, and reports the pinned revision without modifying or building AOSP. Added four fixture-based tests for valid inventory and fail-closed cases; CI now runs these tests and watches the new files on both push and pull requests.
- Added a read-only native SystemUI source inventory tool and runbook. It resolves SystemUI through the parent frameworks/base manifest project, checks the nested packages/SystemUI module, Android.bp, and AndroidManifest.xml, and reports the exact frameworks/base revision. Added four fixture-based tests and wired them into platform CI for push and pull requests. This is source-discovery tooling only; no AOSP source patch or build has occurred. Extended the inventory to discover candidate status-bar, notification, Quick Settings, keyguard, and privacy source paths with bounded examples; these are search hints, not proof of runtime behavior.
- Latest platform-config run before the Launcher3 contract wiring passed: https://github.com/youssefali-sudo/SUPY/actions/runs/52168255894. Latest security static-check run before the Launcher3 contract wiring passed: https://github.com/youssefali-sudo/SUPY/actions/runs/52168255952.
- Launcher3 contract CI after commit 2ca6bdaa6709380d35de0c1eb4b59cf62eb17fbd completed successfully: https://github.com/youssefali-sudo/SUPY/actions/runs/52168604080. The run passed the Launcher3 validator and all eight Launcher3 policy tests; it does not prove AOSP integration or device boot.
- Launcher3 source inventory CI initially exposed one incorrect assertion, which was corrected. Follow-up platform-config run #52168892125 passed: https://github.com/youssefali-sudo/SUPY/actions/runs/52168892125. The four Launcher3 inventory tests and eight Launcher3 contract tests passed; this validates the tooling against fixtures, not a real AOSP checkout.
- Native SystemUI inventory CI run #52169322858 passed for commit 98eb851fd08d3687ae7443864b1fc898c7924db5: https://github.com/youssefali-sudo/SUPY/actions/runs/52169322858. This validated the initial four fixture tests; it did not inspect a real AOSP tree.
- SystemUI source-area discovery enhancement and its fixture test were added in commits be4379a8da44d52c4ff5acd320851d436008fa14, a26d5c3928e3a9d87931a03f05243dc71c6bc2fd, 920a7becd4c469a760e22597905b043e97258260, and 3afb38b9b0cf73316a2e43838b49fd59ce1fbddd. Latest platform-config run #52169445954 is pending; the new discovery test is not yet verified.
- Redesigned the root README with explicit OS-vs-APK clarification, project status badges, workflow badges, approved brand artwork, and a conceptual platform architecture diagram. Added media asset documentation; no running-system screenshots exist yet.
- Accepted ADR-0005 to use the official `android-latest-release` manifest as the initial AOSP baseline candidate; as of 2026-12-27 it resolves to the Android 17 QPR2 release branch. The exact resolved manifest revision still must be captured at sync time.
- Updated the generic Cuttlefish baseline candidate to `aosp_cf_x86_64_only_phone-userdebug` based on current AOSP Cuttlefish documentation, and aligned the guarded build script and reproducible build plan. This remains unbuilt.

## Verified automation
- GitHub Actions workflow: SUPY OEM configuration validation.
- Latest previously inspected OEM validation run: successful.
- OEM example JSON Schema validation: passed.
- OEM schema unit tests: passed.
- Run record: https://github.com/youssefali-sudo/SUPY/actions/runs/52158898823
- The general UI design-token JSON has not yet been wired into an Android platform build. Brand identity tokens are now checked against the Android color/string source resources in CI.
- SUPY platform-property, Settings catalog, Android brand-resource, source-sync-script, SystemUI contract, and Launcher3 contract checks are configured in the free platform CI job. Runs #52168255894 and #52168604080 passed; the latter includes the Launcher3 contract validator and eight policy tests.
- The launcher workflow run failed during Android SDK setup because the action attempted to install the obsolete SDK package named `tools`. The Gradle assemble step was skipped; no launcher APK was produced by that run.
- Launcher workflow run: https://github.com/youssefali-sudo/SUPY/actions/runs/52160319948

## Actual implementation and verification status
- OEM configuration contract and validator are committed; this is tooling for configuration data, not an Android OS implementation.
- AOSP build planning and read-only host preflight tooling are committed, but no build host has been provisioned or validated.
- Initial SUPY Android product-property source, shared product identity fragment, a dedicated product-fragment validator, and unit tests are committed; the fragments have not been included in a real AOSP target product or built into an image.
- SUPY Settings currently consists of a proposed information architecture and validated catalog data only; no Settings application or privileged platform operation has been implemented.
- No AOSP source checkout or system image has been built. The new source-sync script is preparation only and has not been executed.
- ADR-0005 is a source-selection decision only; the `android-latest-release` manifest has not been synced and no resolved manifest revision has been recorded.
- The updated Cuttlefish build script has not been executed against an AOSP checkout; its target availability and output layout still require confirmation in the pinned source tree.
- No AOSP emulator image has been booted.
- No SUPY platform configuration has been built into an Android image yet.
- No device has been selected for purchase or flashed.
- No device has been qualified.
- No kernel, BSP, vendor driver, or firmware compatibility is confirmed for a SUPY build.
- The Kotlin/Jetpack Compose launcher source remains a standalone UI prototype only. It is not the product deliverable and is not a custom ROM.
- No cloud service is deployed.
- No AI model is integrated.
- No security certification or independent audit has been performed.
- The security baseline and gates are currently documented requirements; none of the newly documented controls are claimed as implemented or verified in a booted SUPY image.
- No penetration test, independent security audit, or release-security gate sign-off has been completed.
- No OEM customer or partnership is confirmed.

## Current hardware direction
- Product scope: smartphones and tablets.
- No reference device has been approved for Ubuntu Touch.
- The previous Pixel 8a and Pixel Tablet notes belong to the historical Android feasibility research; they do not establish Ubuntu Touch compatibility.
- The exact make, model, hardware revision and codename must be checked against the official UBports device catalogue before any device decision.
- No purchase, bootloader change, flashing or partition modification is authorized by the platform decision.
- The device path must be explicitly identified as Halium-based or mainline Linux; vendor binary and kernel requirements must be documented.

## Current phase 0 exit blockers
1. Identify an exact candidate phone/tablet model and hardware revision.
2. Verify its Ubuntu Touch port status and feature completeness using official UBports records.
3. Determine Halium versus mainline Linux requirements, vendor dependencies and recovery feasibility.
4. Identify a suitable free/available Linux build environment and validate its capacity.
5. Select and pin an upstream Ubuntu Touch release/channel and reproduce an unmodified baseline build/boot.
6. Review SUPY security, update, licensing and device-support ownership.

## Remaining roadmap
- Phase 1 — Ubuntu Touch device feasibility and upstream baseline: not started; blocked on exact-device, build-host and port verification.
- Phase 2 — SUPY OS product layer: planning started; implementation is gated by a reproducible upstream Ubuntu Touch baseline build and boot.
- Phase 3 — SUPY CLOUD: not started.
- Phase 4 — SUPY BRAIN and first-party apps: not started.
- Phase 5 — OEM readiness: specification and initial config-validation tooling started; integration, signing, OTA, and qualification not started.
- Phase 6 — Commercial pilot: not started; no partner confirmed.

## Working rule
Do not mark a capability as implemented, compatible, secure, certified, or production-ready without reproducible evidence and an accountable review.

## Adoption readiness — 2026-12-27

- Added the project adoption proposal at `ADOPTION_PROPOSAL.md`, including the current infrastructure gap and a device-first collaboration milestone.
- Updated `CONTRIBUTING.md` to make Ubuntu Touch + Lomiri the active contribution path and to distinguish historical AOSP artifacts.
- Updated `SECURITY.md` with private vulnerability-reporting guidance and explicit limits on response guarantees.
- Added the adoption/partnership documentation index under `docs/ADOPTION/`.
- Corrected the root README so it no longer describes AOSP as the active product base.
- Repository visibility remains private. Project-authored software/configuration and original documentation now have separate license files; the scope and publication checks are documented in `docs/LICENSING_REVIEW.md`. Public release is still blocked on provenance, dependency, third-party asset and secret review, plus an explicit owner-controlled visibility change.
- These are documentation and project-governance improvements only. They do not constitute an Ubuntu Touch source sync, system build, boot test, or device qualification.

## Licensing and publication gate

- Preliminary licensing review: [docs/LICENSING_REVIEW.md](LICENSING_REVIEW.md).
- Added `LICENSE` for eligible SUPY-authored software/configuration under GPL-3.0-or-later.
- Added `LICENSE-DOCS.md` for eligible original project documentation under CC BY 4.0.
- SUPY name, logo and brand identity are excluded from those grants; third-party/upstream components retain their own licenses.
- The scope and pre-publication checks are recorded in `docs/LICENSING_REVIEW.md`; provenance and rights review remains incomplete.
- The repository remains private; no visibility change has been authorized.


## Arabic project guides — 2026-12-27

- Added `docs/AR/PROJECT_OVERVIEW.md`, an Arabic explanation of the project, actual engineering status, contribution path and licensing boundaries.
- Added `docs/AR/ROADMAP.md`, an Arabic phase-by-phase roadmap with explicit exit criteria and current evidence-based status.
- Linked both guides from the root README.
- These changes are documentation only; no source build, image, boot test or device qualification was performed.


## Device qualification framework — 2026-12-27

- Added `docs/AR/DEVICE_QUALIFICATION.md` with a documented, evidence-based process for selecting a phone/tablet reference target.
- The framework separates exact model identity, official UBports support, hardware path (Halium or mainline), build/maintenance feasibility, recovery planning, and scored review.
- Added rejection gates for unknown device identity, untrusted hardware sources, missing recovery plans, and unrealistic build/maintenance paths.
- No device has been selected or qualified; no Ubuntu Touch source sync, SUPY build, boot test, purchase, flashing, or device modification has occurred.
- Existing AOSP work and all prior documentation remain preserved. This change adds documentation only.


## Preliminary UBports device research — 2026-12-27

- Added `docs/AR/DEVICE_CANDIDATES_RESEARCH_2026-12.md` based on official UBports reference-device and per-device records reviewed on 2026-12-27.
- Preliminary tablet research candidates: Volla Tablet and the exact Lenovo Tab M10 HD 2nd Gen LTE variant (X306X); preliminary phone candidate: Fairphone 5.
- The document records device-specific release channels, hardware-path information where shown, model/stock-firmware constraints, and known feature limitations. It does not claim SUPY compatibility.
- No candidate has passed the full qualification gates; no final scores, purchase decision, build, boot, or device modification are claimed.
- Prior AOSP artifacts and all earlier SUPY documentation remain preserved.


## Board-independent SUPY Core foundation — 2026-12-27

- Accepted ADR-0007: the shared SUPY Core is separated from board-specific support packages; no universal boot image is promised.
- Added docs/UBUNTU_TOUCH/SUPY_CORE_ARCHITECTURE_V1.md and core/README.md to define the shared userland/product layer and the board-specific boundary.
- Added core/include/supy/platform/provider_v1.h: a versioned, read-only C interface for reporting board identity and capability state. It does not expose privileged hardware actions.
- Added config/platform/supy-core-contract.v1.json and config/platform/board-profile.template.json.
- Added scripts/platform/validate_board_profile.py and tests/test_board_profile.py to validate board-profile metadata and reject unsupported or unqualified claims.
- Added tests/platform/provider_header_smoke.c and .github/workflows/supy-core-contract.yml for automated structural, unit and C-header checks.
- These are source contracts and validation scaffolding only. No runtime daemon, Ubuntu Touch package, upstream source build, system image or boot test has been completed.
- No physical components are required for this phase. A future board-support package and real hardware/build partner will still be required to qualify any board.
- All previous AOSP work, device research and project documentation remain preserved.


## SUPY Capability Service — initial source milestone (2026-12-27)

- Added `core/src/capability_service/` with a C++17 capability registry and a Qt D-Bus service implementation.
- Added the read-only system-bus API `org.supy.Core1`, object path `/org/supy/Core1`, and methods `GetVersion`, `GetSnapshotJson`, and `GetCapabilityState`.
- Added CMake build configuration, a registry contract test, D-Bus activation/policy templates, and a hardened systemd service template.
- The service reads only bounded device-tree model metadata where available plus kernel/architecture metadata. It does not load board-provider plugins; all hardware capabilities remain `unknown`.
- Added a GitHub Actions workflow to compile the service and run its automated tests.
- This milestone is source implementation plus CI validation scaffolding. It is not yet an installed Ubuntu Touch package, a confirmed D-Bus activation on a target, a board provider, or a bootable SUPY image.
- No physical hardware, purchase, flashing, or device modification was required.


## First executable product components — 2026-12-27

- Added `APPS/supy-notes/Main.qml`: a local Qt Quick notes application source with SQLite-backed create, edit, list and delete flows. It has no network or cloud integration and is not yet packaged as an Ubuntu Touch Click app.
- Added `BRAIN/policy/action_policy.py`: a fail-closed policy gate for model-proposed actions. It allowlists a few navigation intents, requires a confirmation flag for note mutations, and denies unknown/privileged actions. It does not execute actions or include an LLM.
- Added `CLOUD/sync/offline_queue.py`: a SQLite offline outbox with bounded JSON payloads, idempotent event IDs, pending reads and acknowledgements. It has no network transport, server, identity or encryption implementation.
- Added `SECURITY/audit/hash_chain.py`: a SHA-256 hash-chained local audit log and tamper verification. It is not a digital signature or protection against an attacker who can rewrite the entire log and trusted anchor.
- Added focused unit tests for the BRAIN policy, CLOUD outbox and SECURITY audit chain, plus `.github/workflows/supy-product-components.yml`.
- SUPY product-components CI run 52175575120 completed successfully: Python compilation, all three test suites and the SUPY Notes source-contract checks passed.
- SUPY capability service CI run 52175290695 completed successfully: CMake configure, C++ build, registry tests and D-Bus metadata checks passed.
- These results verify source compilation/tests in GitHub-hosted Linux CI only. They do not prove installation or runtime behavior on Ubuntu Touch hardware.
- Still not implemented: app store/package manager, production cloud backend, model runtime or speech stack, full device security/verified boot, Ubuntu Touch source integration, OTA/recovery, or a bootable SUPY image.


## Three-stage engineering increment — 2026-12-28

### Stage 1 — Cellular and phone foundation
- Extended the read-only oFono probe to report SIM presence, operator name, roaming state, registration state, and bounded signal strength.
- Added tests for multiple modem endpoints, absent SIM metadata, invalid signal-strength values, unavailable backend, and privacy exclusions.
- SUPY Phone remains a user-confirmed handoff to platform `tel:` and `sms:` handlers. Dual-SIM slot selection, inbox/history, direct call/SMS APIs, and hardware validation remain open.
- Capability-service and core-contract CI for the telephony increment completed successfully on the earlier stage commit; the latest multi-modem test commit has a new run pending.

### Stage 2 — Application permission foundation
- Added `OS/apps/permissions.py`, a fail-closed policy requiring a known permission, declaration in the app manifest, and explicit grant input.
- Added tests for explicit grants, undeclared permissions, unknown permissions, malformed inputs, and app-specific decisions.
- This is a policy primitive only. There is no persistent trusted grant store, consent UI, AppArmor profile generation, or enforcement at OS service boundaries yet.

### Stage 3 — Update/release safety foundation
- Added `OS/update/release_manifest.py` to validate release metadata, strict version advancement, minimum OS version, target board, security patch date, artifact size, and SHA-256 digest.
- The validator explicitly returns publisher authentication and installation permission as false. A digest is not a publisher signature.
- Still required before OTA: signed metadata, trusted key storage and rotation, rollback protection, atomic update/recovery design, and device-specific boot qualification.

### Current evidence boundary
- Python source and policy tests are included in product-component CI.
- C++ telephony code is compiled and tested in GitHub-hosted Linux CI, not on a physical modem.
- No SUPY image, installer, OTA updater, hardware port, or device qualification is claimed.


## SUPY App Manager — read-only inventory milestone (2026-12-28)

- Added `OS/apps/catalog.py` to discover application source directories in a deterministic order, validate each manifest and entrypoint through the shared registry, and report invalid entries.
- Duplicate application IDs block every conflicting inventory entry. Symlinked application directories are rejected.
- Added `supyctl app-manager` for a local read-only inventory, including declared permissions and explicit capability boundaries.
- Added tests for valid inventory, invalid manifests, duplicate IDs, deterministic ordering, empty directories, and symlink rejection.
- The inventory does not install, launch, update, uninstall, persist permission grants, or enforce runtime permissions. `source_available` is not the same as installed or launchable.
- Product CI run [52178753435](https://github.com/youssefali-sudo/SUPY/actions/runs/52178753435) completed successfully, including compilation, the five App Manager inventory tests, the read-only CLI inventory, and the existing product-component suites.

- [SUPY App Manager and Lomiri shell integration plan](UBUNTU_TOUCH/SUPY_APP_MANAGER_AND_SHELL_INTEGRATION_V1.md) defines the next platform adapter and trusted shell boundaries; it is a plan, not a runtime integration.


## Click package adapter — metadata validation milestone (2026-12-28)

- Added `OS/apps/click_adapter.py` to validate staged Ubuntu Touch Click package metadata against an explicitly supplied target profile.
- Validates reverse-domain package identity, numeric version, exact target framework, declared hooks, AppArmor policy version and policy-group allowlist, desktop entry, approved QML runtime, QML entrypoint and icon resource.
- Rejects path traversal, symlink traversal, unsupported AppArmor groups, invalid launcher metadata and shell control characters.
- Added fixture-based tests for valid metadata, framework mismatch, unknown AppArmor groups, shell command rejection, path escape, missing icon, symlinked launcher target and missing QML entrypoint.
- Added product CI coverage for the Click adapter tests on push and pull requests.
- The adapter is metadata validation only: it does not build a .click archive, install, launch, create AppArmor profiles, or enforce device policy. Framework and AppArmor compatibility remain dependent on a pinned, qualified Ubuntu Touch target profile.
- Upstream Click package structure and confinement requirements are documented by UBports: https://docs.ubports.com/en/latest/appdev/platform/click.html


## App security and App Manager increment — 2026-12-28

- Added a persistent SQLite permission-decision store with per-user/per-app/per-permission scope, deny-by-default behavior, and grant/deny/revoke audit events.
- Added SUPY-PERM/1 exact request envelopes, UUID replay protection, and a fixed permission/resource/operation binding map.
- Added SUPY-TRUST/1 manifest-digest trust evaluation with fail-closed behavior and delegated signature verification.
- Added a resource identity guard contract that requires a D-Bus peer credential assertion and an OS-provided identity resolver; the resolver itself is not yet implemented or authenticated by this module.
- Added App Manager source/installed reconciliation with explicit version-mismatch reporting.
- Corrected the App Manager aggregation test to expect version drift when source version 0.1.0 differs from installed version 1.0.0.
- Product-components CI run [52184121904](https://github.com/youssefali-sudo/SUPY/actions/runs/52184121904) completed successfully: all 29 steps passed, including app manager, permission store, resource guard, permission protocol, trust registry, settings and SUPY Notes source checks.
- Security static checks run [52184121905](https://github.com/youssefali-sudo/SUPY/actions/runs/52184121905) was still in progress at the last status check; do not treat it as passed until GitHub reports a completed success.
- These are code contracts and CI validation, not device-level enforcement. Production D-Bus identity resolution, protected publisher-key storage, cryptographic signature implementation, AppArmor attribution, consent UI, privileged resource services, direct telephony APIs, OTA installation and physical device validation remain open.
- The repository is public, but publication does not imply that a bootable image, device port or production-ready OS exists.
