# SUPY Device Support Manifest Template

> Copy this file once per exact device target. Do not use a family name as a substitute for a model/revision identifier.

## Identity
- SUPY target ID:
- OEM / manufacturer:
- Commercial model:
- Exact model number:
- Hardware revision:
- Device codename:
- Form factor: phone / tablet
- SoC and board:
- RAM / storage variants:
- Display configuration:

## Platform compatibility
- AOSP baseline and tag:
- Android API level:
- Vendor BSP release:
- Vendor security patch level:
- Kernel source revision:
- Kernel version / GKI branch:
- Device tree revision:
- HAL and vendor interface versions:
- Vendor image / firmware package identifiers:
- Required proprietary components:
- Binary redistribution rights reviewed: yes / no / pending
- Source and license inventory location:

## Boot, security, and recovery
- Bootloader unlock/lock policy:
- Verified Boot / AVB configuration:
- Rollback protection:
- Partition layout:
- Recovery / factory restore procedure:
- OTA mechanism:
- Signing-key ownership:
- SELinux mode:
- Encryption support:
- Known security limitations:

## Hardware subsystem matrix
For each item record status as NOT_TESTED, PASS, FAIL, BLOCKED, or NOT_APPLICABLE and link test evidence.

| Subsystem | Status | Test build | Evidence / issue |
|---|---|---|---|
| Boot and recovery | NOT_TESTED | | |
| Display and brightness | NOT_TESTED | | |
| Touch and rotation | NOT_TESTED | | |
| Audio and microphones | NOT_TESTED | | |
| Cameras | NOT_TESTED | | |
| GPU and graphics | NOT_TESTED | | |
| Wi-Fi | NOT_TESTED | | |
| Bluetooth | NOT_TESTED | | |
| USB and peripherals | NOT_TESTED | | |
| Sensors | NOT_TESTED | | |
| Charging and battery | NOT_TESTED | | |
| Thermal behavior | NOT_TESTED | | |
| Suspend / resume | NOT_TESTED | | |
| Cellular / modem / IMS (phone) | NOT_TESTED | | |
| Biometrics | NOT_TESTED | | |
| Encryption and key storage | NOT_TESTED | | |
| OTA update and recovery | NOT_TESTED | | |
| Tablet keyboard / stylus / dock | NOT_TESTED | | |

## Qualification
- G0 Rights:
- G1 Buildability:
- G2 Boot and recovery:
- G3 Core hardware:
- G4 Android compatibility:
- G5 Security:
- G6 Performance:
- G7 OTA:
- G8 Product readiness:

## Support lifecycle
- Vendor BSP support end date:
- Kernel security maintenance owner:
- SUPY maintenance owner:
- Planned support end date:
- Critical vulnerability escalation path:
- Open blockers:
- Qualification reviewer:
- Last reviewed:
- Overall status: RESEARCH_ONLY / INTEGRATION / ENGINEERING_SUPPORTED / SUPY_CERTIFIED / OEM_PRODUCTION

## Evidence rules
- A status must link a dated test result, build ID, device identifier, and responsible reviewer.
- Emulator results must be labelled EMULATOR and cannot satisfy physical hardware gates.
- Missing vendor rights, binaries, or recovery instructions block release qualification.
- SUPY_CERTIFIED and OEM_PRODUCTION require formal approval; they are not self-assigned labels.
