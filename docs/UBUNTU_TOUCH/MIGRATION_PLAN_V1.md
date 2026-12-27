# SUPY OS migration plan: Ubuntu Touch + Lomiri v1

- Date: 2026-12-27
- Status: Planning baseline accepted; no source migration, build or device change performed
- Decision: ADR-0006
- Product: SUPY OS for phones and tablets
- Working constraint: tablet-only access and zero paid infrastructure

## 1. Target architecture

SUPY will be a product layer on top of the upstream Ubuntu Touch platform, not a replacement for its kernel, hardware abstraction, compositor or trusted system services.

| Layer | Upstream responsibility | SUPY work boundary |
|---|---|---|
| Hardware | Supported kernel/device port; Halium or mainline path | Only device-qualified configuration; no invented drivers or blobs |
| Base OS | Ubuntu Touch root filesystem and system services | SUPY defaults, release policy and product metadata |
| Shell | Lomiri shell, compositor, launcher and convergent surfaces | SUPY identity, reviewed shell configuration and upstreamable changes |
| System controls | AppArmor, trust store, permission agents, updates and package controls | Preserve upstream security boundaries; add policy only with tests |
| Apps | UBports core apps and application frameworks | SUPY first-party apps and Arabic-first experience |
| Distribution | Upstream packaging, updates and device delivery | SUPY release manifests, signing governance, support matrix and notices |

The upstream architecture distinguishes Halium devices (Android vendor kernel/HAL bridge) from mainline devices (upstream Linux kernel and direct drivers). SUPY must select one supported path per device; it must not blend assumptions from both.

## 2. Migration principles

1. **Preserve history:** all AOSP artifacts remain in Git as historical work until separately reviewed.
2. **No false port claims:** a device is not supported because it runs Android or appears in a generic Linux device list.
3. **Upstream first:** prefer existing UBports ports, upstream device support and documented extension points over private forks.
4. **Security boundaries stay upstream-owned:** do not replace AppArmor, permission prompts, trust store, system update or privileged services casually.
5. **Branding is not a shell fork:** start with supported theme/configuration and documented extension points; fork Lomiri only if evidence proves it necessary.
6. **No device writes during planning:** no bootloader unlock, flashing, partition changes or destructive installation.
7. **No paid dependencies:** use repository documentation and free CI for lightweight checks; do not claim CI can build a full mobile OS unless a measured runner capacity proves it.
8. **License hygiene:** record upstream source, license, copyright and modification obligations before importing code.

## 3. Work phases

### Phase 0 — Decision and repository transition

- [x] Record Ubuntu Touch + Lomiri as the new active direction (ADR-0006).
- [x] Preserve existing AOSP work and record its historical status.
- [x] Create this migration plan and update the project overview.
- [ ] Add a machine-readable upstream component inventory.
- [ ] Review every Android-only workflow and document whether it is archived, retained for history or disabled from active product claims.

### Phase 1 — Device feasibility (no purchase, no flashing)

- [ ] Identify exact candidate device make/model/revision/codename from information the project owner can safely read.
- [ ] Check the official UBports device list and exact feature status.
- [ ] Determine whether the candidate is Halium-based or mainline.
- [ ] Record required kernel, vendor image/firmware, Android base version (if Halium), bootloader constraints and known limitations from official port records.
- [ ] Reject unsupported devices unless a credible, maintainable porting plan and build host are available.
- [ ] Confirm a safe restore path and data backup before any future device work.

**Exit condition:** one exact device with a documented supported port and a viable recovery/build plan, or a clear decision to defer physical-device support.

### Phase 2 — Upstream baseline

- [ ] Select the exact official Ubuntu Touch release/channel and pin source revisions.
- [ ] Reproduce the upstream build using the documented UBports build environment.
- [ ] Boot the unmodified upstream image in a supported test target/device.
- [ ] Capture boot logs, system version, source revisions and test evidence.
- [ ] Verify touch, display rotation, networking, audio, suspend/resume, storage and update behavior on the declared target.

**Exit condition:** upstream baseline builds and boots reproducibly on the exact target with a recorded test report.

### Phase 3 — SUPY product layer

- [ ] Add SUPY identity and artwork using supported upstream mechanisms.
- [ ] Define Arabic-first language, RTL/LTR and phone/tablet adaptive behavior.
- [ ] Establish first-party app boundaries and app distribution approach.
- [ ] Define default privacy/security settings without weakening upstream controls.
- [ ] Implement SUPY-owned components as isolated packages or upstreamable patches.
- [ ] Add automated lint, package metadata, license and configuration checks.

**Exit condition:** SUPY-branded image builds from pinned sources without breaking upstream shell or system services.

### Phase 4 — Security, updates and support

- [ ] Threat-model the selected device port and SUPY product changes.
- [ ] Verify AppArmor confinement, permission prompts and service privileges.
- [ ] Define image signing key custody, release signing, update channels and rollback/recovery.
- [ ] Establish vulnerability intake and upstream patch tracking.
- [ ] Create a device support matrix and end-of-support policy.
- [ ] Run regression tests after every upstream security update.

**Exit condition:** reviewed security model, reproducible signed release process and tested recovery/update path.

### Phase 5 — Release qualification

- [ ] Functional and accessibility testing in Arabic and English.
- [ ] Performance, battery and thermal measurements on the target.
- [ ] Camera, sensors, audio, modem and connectivity validation where present.
- [ ] OTA update and recovery tests.
- [ ] License and third-party notices review.
- [ ] Independent security review before public production claims.

**Exit condition:** a release candidate with traceable evidence for the exact supported device(s).

## 4. Repository layout proposal

Keep AOSP material in place as historical records. Add new Ubuntu Touch work in clearly separated paths:

- `docs/UBUNTU_TOUCH/` — architecture, migration and port feasibility.
- `config/ubuntu-touch/` — versioned SUPY product metadata and upstream component inventory.
- `scripts/ubuntu-touch/` — read-only inspection and validation tools first.
- `tests/ubuntu-touch/` — deterministic checks for metadata and policy.
- `assets/branding/` — shared SUPY artwork, after license and format review.

Do not move or delete `device/supy/`, `scripts/aosp/`, Android resource sources or AOSP decision records until each artifact has been classified. Android-only code must not silently enter a Ubuntu Touch build.

## 5. Tablet-only / free workflow

The tablet browser can edit repository docs, inspect public device records and trigger lightweight GitHub Actions. It cannot be treated as a full Ubuntu Touch build host or safe flashing workstation.

Use GitHub Actions only for lightweight validation (JSON, Markdown, scripts, policy tests). A full build requires a Linux environment matching the upstream requirements and sufficient storage/RAM; verify actual capacity before attempting source sync. No paid cloud service is assumed.

## 6. Current blockers

- Exact target tablet/phone model and hardware revision are not recorded in this plan.
- Device support and feature completeness have not been checked for the user's tablet.
- No Ubuntu Touch source checkout or build has been performed.
- No Lomiri image has been booted for SUPY.
- No device has been modified or qualified.
- No Linux build host has been validated.
- Android app compatibility via Waydroid is not assumed or guaranteed.

## 7. Official technical references

- Architecture layers: https://ubports.com/architecture
- Porting overview and Halium/vendor dependency: https://docs.ubports.com/en/latest/porting/introduction/Intro.html
- Porting and device workflow: https://ubports.com/members/group/core-development-porting-42
- Official supported-device catalogue: https://devices.ubuntu-touch.io/
- Current project and release information: https://ubports.com/
- Kernel and hardware abstraction: https://docs.ubports.com/en/latest/systemdev/kernel-hal.html

## 8. Engineering rule

A SUPY feature is complete only when its source is pinned, its build is reproducible, it boots on a declared target, and its acceptance tests pass. A documentation commit or CI metadata check is not a bootable operating system.
