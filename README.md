<div align="center">

<img src="assets/branding/supy-wordmark.svg" alt="SUPY OS" width="440"/>

### Beyond Hardware. Powered by Software.

**AOSP-derived operating system platform for phones and tablets.**

![Project stage](https://img.shields.io/badge/stage-Engineering%20Foundation-2563eb?style=for-the-badge)
![Android baseline](https://img.shields.io/badge/AOSP-Android%2017%20QPR2%20candidate-3978a8?style=for-the-badge)
![Device support](https://img.shields.io/badge/device%20support-Not%20qualified-64748b?style=for-the-badge)
![System image](https://img.shields.io/badge/system%20image-Not%20built-b45309?style=for-the-badge)

[![SUPY platform config](https://github.com/youssefali-sudo/SUPY/actions/workflows/supy-platform-config.yml/badge.svg?branch=main)](https://github.com/youssefali-sudo/SUPY/actions/workflows/supy-platform-config.yml)
[![Security static checks](https://github.com/youssefali-sudo/SUPY/actions/workflows/security-static-checks.yml/badge.svg?branch=main)](https://github.com/youssefali-sudo/SUPY/actions/workflows/security-static-checks.yml)
[![OEM config validation](https://github.com/youssefali-sudo/SUPY/actions/workflows/oem-config-validation.yml/badge.svg?branch=main)](https://github.com/youssefali-sudo/SUPY/actions/workflows/oem-config-validation.yml)

</div>

---

## What is SUPY OS?

SUPY OS is a complete Android operating-system product built on the **Android Open Source Project (AOSP)**. SUPY is integrated into Android's platform layers: framework, SystemUI, Settings, Launcher3, product configuration, and—once a specific device is qualified—its device adaptation layer.

**SUPY OS is not a standalone launcher, website, or APK.** The intended deliverable is a bootable system image for a declared compatible target. Android apps may run on the operating system, but SUPY OS itself is the operating system.

> **Honest project status:** Engineering foundation and specifications are in progress. No complete AOSP source checkout, SUPY system image, emulator boot, physical-device flash, or device qualification is currently claimed.

<div align="center">
  <img src="assets/branding/supy-symbol.svg" alt="SUPY shield and S symbol" width="132"/>
  <p><em>Official SUPY identity — reserved for SUPY system branding, not substituted for third-party app icons.</em></p>
</div>

## Platform architecture

![SUPY OS platform architecture](docs/media/supy-os-platform-architecture.svg)

The diagram describes the intended platform boundaries. It is an architecture illustration, not a screenshot of a running build.

| Layer | Responsibility |
|---|---|
| SUPY experience | Native home experience, Settings integration, system visual identity |
| Android platform | Framework services, package management, window/task management, keyguard and permissions |
| AOSP foundation | Upstream Android source, pinned manifest and build system |
| Device adaptation | Kernel, device tree, HAL, vendor interface and firmware for each qualified model |
| Cross-cutting controls | Verified Boot, SELinux, update signing, security review and test evidence |

## Design direction

- **Brand:** approved blue-and-silver shield with a flowing S mark.
- **Form factors:** phones and tablets, using adaptive layouts rather than stretched phone screens.
- **Languages:** Arabic-first planning, with RTL Arabic and LTR English support requirements.
- **Product model:** SUPY Original, with controlled White Label identity options for OEM partners.
- **Priorities:** design quality, performance, privacy and platform security.

## Current engineering baseline

| Item | Current decision / state |
|---|---|
| OS foundation | AOSP |
| Initial release candidate | Android 17 QPR2 |
| Manifest | `android-latest-release` |
| Generic virtual target candidate | `aosp_cf_x86_64_only_phone-userdebug` |
| Physical reference device | Not approved |
| AOSP source sync | Not completed |
| SUPY system image | Not built |
| Emulator boot | Not verified |
| Physical device support | Not qualified |

The `android-latest-release` manifest currently points to Android 17 QPR2. The exact resolved manifest revision must be captured at source-sync time because the alias can move. See [ADR-0005](docs/DECISIONS/ADR-0005-aosp-17-qpr2-baseline-candidate.md).

## Engineering progress

<details>
<summary><strong>Architecture and product decisions</strong></summary>

- [x] AOSP selected as the operating-system foundation.
- [x] SUPY Original and controlled White Label direction documented.
- [x] Phone and tablet product scope documented.
- [x] SUPY product identity properties prepared.
- [x] SystemUI and Launcher3 platform integration contract documented.
- [ ] AOSP source checkout and resolved manifest capture.
- [ ] Clean upstream AOSP baseline build and Cuttlefish boot.
- [ ] SUPY product configuration compiled into an image.
- [ ] Native SystemUI / Launcher3 source integration and regression testing.
- [ ] Physical reference-device qualification.

</details>

<details>
<summary><strong>Security and release engineering</strong></summary>

- [x] Initial threat model and security baseline documented.
- [x] Release security gates and incident response plan documented.
- [x] Repository secret scanning and dependency-audit workflow configured.
- [ ] Security workflow findings reviewed and closed.
- [ ] Verified Boot / AVB configuration validated on a declared target.
- [ ] OTA, recovery and rollback tested.
- [ ] Independent security review and compatibility testing.

</details>

<details>
<summary><strong>Design and identity</strong></summary>

- [x] SUPY symbol and wordmark assets.
- [x] Versioned brand tokens.
- [x] System UI foundation and adaptive layout requirements.
- [x] Platform architecture illustration.
- [ ] Actual AOSP resource overlays built and visually verified.
- [ ] Running-system screenshots from a verified image.

</details>

## Repository guide

| Area | Contents |
|---|---|
| `docs/AOSP/` | AOSP platform integration and SystemUI / Launcher3 contracts |
| `docs/BUILD/` | Build host requirements, Cuttlefish baseline and reproducible build plan |
| `docs/DECISIONS/` | Architecture decision records |
| `docs/SECURITY/` | Threat model, security baseline and release gates |
| `docs/UI/` | System UI, Settings and branding specifications |
| `device/supy/` | Initial SUPY product metadata fragments; not yet a complete device tree |
| `config/` | Versioned product, UI and settings configuration |
| `assets/branding/` | Approved SUPY identity artwork |
| `docs/media/` | Architecture illustrations and project documentation visuals |
| `.github/workflows/` | Free CI validation and security workflows |

Start here:
- [Current project status](docs/STATUS.md)
- [AOSP engineering index](docs/AOSP/README.md)
- [AOSP baseline decision](docs/DECISIONS/ADR-0005-aosp-17-qpr2-baseline-candidate.md)
- [SystemUI + Launcher3 integration contract](docs/AOSP/SUPY_SYSTEMUI_LAUNCHER3_PLATFORM_INTEGRATION_V1.md)
- [Reproducible build plan](docs/BUILD/REPRODUCIBLE_BUILD_PLAN.md)
- [Security program](docs/SECURITY/README.md)
- [SUPY brand guide](docs/BRANDING/SUPY_OS_BRAND_GUIDE_V1.md)

## Project principles

1. **Platform-native integration:** system surfaces belong in Android's trusted platform layers.
2. **Real app identity:** each installed app keeps its own label and icon resources.
3. **Security by design:** no UI shortcut may bypass Android permission, keyguard, SELinux or Verified Boot boundaries.
4. **Offline-capable core:** essential OS functions must not depend on SUPY CLOUD availability.
5. **Evidence over claims:** a specification, mockup or CI metadata check is not a booted OS feature.
6. **Upstream respect:** preserve AOSP notices, licenses and third-party component obligations.

## Build and contribution rules

- Keep full AOSP source checkouts outside this product repository and track them through Repo manifests.
- Pin the resolved manifest revision for every build record.
- Do not commit private signing keys, credentials, customer data or restricted vendor binaries.
- Do not invent device trees, kernel configurations, vendor blobs or lunch targets.
- Do not flash a generic Cuttlefish image to a physical phone or tablet.
- Mark a feature complete only after build, boot and acceptance evidence exists.
- Security-sensitive platform changes require explicit review.

## Licensing and OEM note

SUPY's intended product model is **SUPY Original + SUPY White Label**. OEM-specific builds require written agreements covering branding, intellectual property, support, update obligations and third-party license compliance. This README is not a commercial license or legal agreement.

AOSP and all included upstream or third-party components remain subject to their respective licenses and notices.
