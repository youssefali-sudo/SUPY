<div align="center">

<img src="assets/branding/supy-wordmark.svg" alt="SUPY OS" width="440"/>

### Beyond Hardware. Powered by Software.

**Ubuntu Touch + Lomiri-based operating system platform for phones and tablets.**

![Project stage](https://img.shields.io/badge/stage-Engineering%20Foundation-2563eb?style=for-the-badge)
![Platform](https://img.shields.io/badge/platform-Ubuntu%20Touch%20%2B%20Lomiri-E95420?style=for-the-badge)
![Device support](https://img.shields.io/badge/device%20support-Not%20qualified-64748b?style=for-the-badge)
![System image](https://img.shields.io/badge/system%20image-Not%20built-b45309?style=for-the-badge)

[![SUPY platform config](https://github.com/youssefali-sudo/SUPY/actions/workflows/supy-platform-config.yml/badge.svg?branch=main)](https://github.com/youssefali-sudo/SUPY/actions/workflows/supy-platform-config.yml)
[![Security static checks](https://github.com/youssefali-sudo/SUPY/actions/workflows/security-static-checks.yml/badge.svg?branch=main)](https://github.com/youssefali-sudo/SUPY/actions/workflows/security-static-checks.yml)
[![SUPY product components](https://github.com/youssefali-sudo/SUPY/actions/workflows/supy-product-components.yml/badge.svg?branch=main)](https://github.com/youssefali-sudo/SUPY/actions/workflows/supy-product-components.yml)\n[![SUPY capability service](https://github.com/youssefali-sudo/SUPY/actions/workflows/supy-capability-service.yml/badge.svg?branch=main)](https://github.com/youssefali-sudo/SUPY/actions/workflows/supy-capability-service.yml)
[![OEM config validation](https://github.com/youssefali-sudo/SUPY/actions/workflows/oem-config-validation.yml/badge.svg?branch=main)](https://github.com/youssefali-sudo/SUPY/actions/workflows/oem-config-validation.yml)

</div>

---

## What is SUPY OS?

SUPY OS is an independent mobile operating-system project for phones and tablets, currently planned on the **Ubuntu Touch + Lomiri** foundation. The project aims to develop a distinct SUPY product experience and integration layer while respecting upstream platform components.

**SUPY OS is not a standalone launcher, website, or APK.** The intended deliverable is a bootable system image for a declared compatible target. Ubuntu Touch ports on many Android-origin devices still rely on Halium and device-specific Android vendor components; selecting Ubuntu Touch does not remove all Android-derived hardware dependencies.

> **Honest project status:** ADR-0006 selects Ubuntu Touch + Lomiri as the active platform direction, and the migration plan is documented. No Ubuntu Touch source checkout, SUPY system image, boot, device modification, or device qualification is currently claimed.

<div align="center">
  <img src="assets/branding/supy-symbol.svg" alt="SUPY shield and S symbol" width="132"/>
  <p><em>Official SUPY identity — reserved for SUPY system branding, not substituted for third-party app icons.</em></p>
</div>

## Platform architecture

![SUPY OS platform architecture](docs/media/supy-os-platform-architecture.svg)

The diagram describes intended platform boundaries. It is an architecture illustration, not a screenshot of a running build.

| Layer | Responsibility |
|---|---|
| SUPY experience | Native system experience, Settings integration and SUPY visual identity |
| Ubuntu Touch / Lomiri | Root filesystem, shell, compositor, system services and permission framework |
| Upstream foundation | Pinned Ubuntu Touch / UBports source components and build system |
| Device adaptation | Halium + matched vendor components, or a verified mainline Linux kernel/port |
| Cross-cutting controls | Boot integrity, update signing, security review and test evidence |

## Design direction

- **Brand:** approved blue-and-silver shield with a flowing S mark.
- **Form factors:** phones and tablets, using adaptive layouts rather than stretched phone screens.
- **Languages:** Arabic-first planning, with RTL Arabic and LTR English support requirements.
- **Product model:** SUPY Original, with controlled White Label identity options for OEM partners.
- **Priorities:** design quality, performance, privacy and platform security.

## Current engineering baseline

| Item | Current decision / state |
|---|---|
| OS foundation | Ubuntu Touch + Lomiri |
| Upstream community | UBports |
| Device path | To be selected per exact device: Halium or mainline Linux |
| Physical reference device | Not approved |
| Ubuntu Touch source sync | Not completed |
| SUPY system image | Not built |
| Device boot | Not verified |
| Physical device support | Not qualified |

See [ADR-0006](docs/DECISIONS/ADR-0006-ubuntu-touch-lomiri-platform.md) and the [Ubuntu Touch migration plan](docs/UBUNTU_TOUCH/MIGRATION_PLAN_V1.md). ADR-0004 and ADR-0005 remain preserved as historical AOSP decisions.

## Engineering progress

<details>
<summary><strong>Architecture and product decisions</strong></summary>

- [x] Ubuntu Touch + Lomiri selected as the active operating-system foundation.
- [x] AOSP decision history preserved as historical work.
- [x] SUPY Original and controlled White Label direction documented.
- [x] Phone and tablet product scope documented.
- [x] Define the board-independent SUPY Core boundary and board-provider contract.\n- [ ] Select and qualify an exact Ubuntu Touch-supported reference device.
- [ ] Pin and reproduce an upstream Ubuntu Touch baseline build.
- [ ] Boot and validate the upstream baseline on the exact target.
- [ ] Add the SUPY product layer and branding.
- [ ] Complete device, security and update qualification.

</details>

<details>
<summary><strong>Security and release engineering</strong></summary>

- [x] Initial threat model and security baseline documented.
- [x] Release security gates and incident response plan documented.
- [x] Repository secret scanning and dependency-audit workflow configured.
- [ ] Review and close security workflow findings.
- [ ] Validate boot integrity on a declared target.
- [ ] Test OTA, recovery and rollback.
- [ ] Complete independent security and compatibility review.

</details>

<details>
<summary><strong>Design and identity</strong></summary>

- [x] SUPY symbol and wordmark assets.
- [x] Versioned brand tokens.
- [x] System UI foundation and adaptive layout requirements.
- [x] Platform architecture illustration.
- [ ] Running-system screenshots from a verified image.

</details>

## First executable SUPY components

The repository now contains small, testable implementations across several
product areas:

- [SUPY Notes](APPS/supy-notes/README.md): local Qt Quick notes app source with
  create, edit, list and delete operations.
- [SUPY BRAIN policy gate](BRAIN/policy/action_policy.py): fail-closed
  allowlist; unknown and privileged model-proposed actions are denied.
- [SUPY CLOUD offline outbox](CLOUD/sync/offline_queue.py): SQLite queue with
  bounded payloads, idempotent event IDs and acknowledgements; no network
  transport is implemented yet.
- [SUPY SECURITY audit chain](SECURITY/audit/hash_chain.py): SHA-256-linked
  local audit records with tamper detection; not a digital signature.
- [SUPY capability service](core/README.md): read-only Qt/D-Bus service source.\n- [SUPY App Manager foundation](OS/apps/README.md): read-only manifest inventory, duplicate-ID blocking and permission-policy metadata.\n- [SUPY App Manager interface](UI/apps/AppManagerPage.qml): Arabic RTL searchable source/installed views; installed-app data remains unavailable until a trusted platform bridge exists.
- [SUPY Click package adapter](OS/apps/CLICK_ADAPTER.md): validates Click metadata against an explicitly pinned Ubuntu Touch target profile.\n- [App Manager + Lomiri integration plan](docs/UBUNTU_TOUCH/SUPY_APP_MANAGER_AND_SHELL_INTEGRATION_V1.md): Click/AppArmor adapter and trusted shell integration boundaries.

[SUPY product component CI](https://github.com/youssefali-sudo/SUPY/actions/workflows/supy-product-components.yml)

These are initial components, not a complete app store, hosted cloud, AI model,
full security platform, installed Ubuntu Touch package or bootable operating
system. Their limits and release gates are recorded in each subsystem.

## SUPY Core runtime milestone

The repository now contains the first read-only capability-service implementation
in `core/src/capability_service/`. It exposes a versioned system D-Bus interface,
uses conservative `unknown` defaults for hardware capabilities, and includes
CMake build/tests plus systemd/D-Bus integration templates.

[Build and packaging notes](packaging/README.md) ·
[Core architecture](docs/UBUNTU_TOUCH/SUPY_CORE_ARCHITECTURE_V1.md) ·
[Capability service CI](.github/workflows/supy-capability-service.yml)

This is not yet an installed Ubuntu Touch package or a hardware-validated
runtime. No board provider, boot image, or device support is claimed.


## Latest verified engineering milestone — 2026-12-28

The application-security foundation now has several separate, testable layers:

- **Persistent permission decisions:** SQLite-backed per-user, per-app grants with deny-by-default behavior and grant/deny/revoke audit events.
- **Permission protocol:** `SUPY-PERM/1` binds a UUID request to an app, declared permission, resource and operation; duplicate request IDs are rejected.
- **Publisher trust contract:** `SUPY-TRUST/1` binds publisher/key metadata to a canonical manifest digest and delegates signature verification to a platform verifier.
- **Resource identity guard:** checks a D-Bus peer-identity contract and requires a platform resolver to derive app/user identity from OS-owned credentials before policy evaluation.
- **App Manager reconciliation:** distinguishes matching packages, version drift, source-only entries, installed-only entries and blocked manifests.

[Latest product-components CI run](https://github.com/youssefali-sudo/SUPY/actions/runs/52184121904) completed successfully. All 29 steps in the product-components job passed, including the permission store, resource guard, trust registry, App Manager, settings and app-manifest checks.

[Latest security static-check run](https://github.com/youssefali-sudo/SUPY/actions/runs/52184121905) was still running when this README update was prepared; its result is intentionally not presented as a pass.

**Important:** these are tested source-level contracts and CI checks. The production D-Bus identity resolver, publisher key store and cryptographic verifier, AppArmor/process attribution, consent UI, privileged resource services and device-level enforcement are not integrated yet. No direct SMS sending, app installation/launch, OTA installation, bootable image or qualified hardware is claimed.

## Immediate engineering gates

1. Choose and verify one exact Ubuntu Touch-supported phone or tablet target.
2. Reproduce an unmodified upstream Ubuntu Touch build and boot before adding SUPY system integration.
3. Implement the platform-owned identity resolver, protected publisher keys and reviewed signature verification.
4. Connect permission decisions to actual service boundaries and AppArmor confinement.
5. Integrate app installation/launch through the supported Click/Lomiri platform services.
6. Build, boot and validate the SUPY product layer on the declared target.
7. Implement signed OTA, recovery and rollback only after boot-chain and target support are established.

The project remains open to maintainers and a device/build partner. See [the adoption proposal](ADOPTION_PROPOSAL.md).

## Repository guide

| Area | Contents |
|---|---|
| `docs/UBUNTU_TOUCH/` | Active Ubuntu Touch architecture and migration planning |
| `core/` | SUPY-owned board-independent core interfaces, capability service source and contracts |
| `packaging/` | D-Bus and systemd integration templates for SUPY Core |
| `scripts/platform/` | Board-profile and platform contract validation |
| `tests/platform/` | SUPY Core interface and capability-registry tests |
| `docs/AOSP/` | Preserved historical AOSP platform research and contracts |
| `docs/BUILD/` | Historical build-host requirements and reproducible build research |
| `docs/DECISIONS/` | Architecture decision records |
| `docs/SECURITY/` | Threat model, security baseline and release gates |
| `docs/UI/` | System UI, Settings and branding specifications |
| `device/supy/` | Historical product metadata; not a complete device tree |
| `config/` | Versioned product and UI configuration |
| `assets/branding/` | Approved SUPY identity artwork |
| `.github/workflows/` | Repository validation and security workflows |

Start here:
- [Arabic project overview](docs/AR/PROJECT_OVERVIEW.md)
- [Arabic engineering roadmap](docs/AR/ROADMAP.md)
- [Arabic device qualification framework](docs/AR/DEVICE_QUALIFICATION.md)
- [December 2026 device candidate research](docs/AR/DEVICE_CANDIDATES_RESEARCH_2026-12.md)
- [Current project status](docs/STATUS.md)
- [Adoption proposal](ADOPTION_PROPOSAL.md)
- [Contribution guide](CONTRIBUTING.md)
- [Security policy](SECURITY.md)
- [Ubuntu Touch migration plan](docs/UBUNTU_TOUCH/MIGRATION_PLAN_V1.md)
- [Ubuntu Touch platform decision](docs/DECISIONS/ADR-0006-ubuntu-touch-lomiri-platform.md)
- [Board-independent SUPY Core architecture](docs/UBUNTU_TOUCH/SUPY_CORE_ARCHITECTURE_V1.md)
- [ADR-0007: board-independent SUPY Core](docs/DECISIONS/ADR-0007-board-independent-supy-core.md)
- [Historical AOSP engineering index](docs/AOSP/README.md)
- [SUPY brand guide](docs/BRANDING/SUPY_OS_BRAND_GUIDE_V1.md)

## Project principles

1. **Platform-native integration:** build on the trusted shell and service layers of the selected upstream platform.
2. **Real app identity:** each installed app keeps its own label and icon resources.
3. **Security by design:** do not bypass platform permission, lock-screen, isolation or boot-integrity boundaries.
4. **Offline-capable core:** essential OS functions must not depend on SUPY cloud availability.
5. **Evidence over claims:** a specification, mockup or CI metadata check is not a booted OS feature.
6. **Upstream respect:** preserve all upstream notices, licenses and third-party obligations.

## Build and contribution rules

- Keep full upstream source checkouts outside this product repository unless a documented exception is approved.
- Pin resolved source revisions for every reproducible build record.
- Do not commit private signing keys, credentials, customer data or restricted vendor binaries.
- Do not invent device trees, kernel configurations, vendor blobs or build targets.
- Do not flash a generic image to a physical phone or tablet.
- Mark a feature complete only after build, boot and acceptance evidence exists.
- Review security-sensitive platform changes carefully.

## Adoption and licensing

SUPY is an open-source project seeking technical collaborators, a build environment and a suitable device partner. Read the [project adoption proposal](ADOPTION_PROPOSAL.md) for the first collaboration milestone.

- Project-authored software and configuration: [GPL-3.0-or-later](LICENSE).
- Original project documentation: [CC BY 4.0](LICENSE-DOCS.md).
- SUPY name and brand identity: excluded from those licenses; see the [brand guide](docs/BRANDING/SUPY_OS_BRAND_GUIDE_V1.md).
- Ubuntu Touch, Lomiri, AOSP, Linux and all third-party components retain their own licenses and notices.

OEM or White Label deployments require separate written agreements covering branding, support, updates and compliance. The repository's GitHub visibility is managed separately from its license files.


## Latest SUPY engineering increments — 2026-12-28

- [SUPY Phone](APPS/supy-phone/README.md): early call/SMS handoff interface; calls and messages still require trusted platform handlers and user confirmation.
- [Telephony probe](core/src/telephony_service/telephony_probe.cpp): read-only oFono discovery for modem capabilities, SIM presence, operator name, roaming and signal strength. Multiple modem endpoints are enumerated; physical SIM-slot selection is not implemented.
- [App permission policy](OS/apps/README.md): fail-closed decision primitive requiring a known, declared permission and explicit grant input. It is not yet wired to OS resource enforcement or a persistent consent UI.
- [Release metadata validation](OS/update/README.md): board/version/size/digest checks for candidate release artifacts. It does not authenticate publishers or permit installation.

These are source-level milestones with CI tests. They do not establish a bootable image, qualified device, installed package, or hardware-tested cellular stack.
