# SUPY Hardware Feasibility and Reference Device Strategy

- Status: Proposed engineering baseline; founder approval required before purchase or device flashing
- Date: 2026-12-27
- Scope: First SUPY OS development targets — smartphones and tablets

## 1. Executive decision

SUPY OS will be designed for both smartphones and tablets from the beginning, using one shared platform architecture with adaptive form-factor experiences.

For early compatibility research, the recommended **candidate reference pair** is:
- **Phone candidate:** Google Pixel 8a (`akita`)
- **Tablet candidate:** Google Pixel Tablet (`tangorpro`)

These are development reference candidates, not SUPY's final OEM hardware platform and not a purchase instruction. Do not buy either device until availability, cost, bootloader policy, exact hardware revision, required factory/vendor images, and practical build access have been verified.

## 2. Why this pair is useful

Google's AOSP kernel documentation lists both Pixel 8a and Pixel Tablet with factory-supported GKI kernel branches based on the Android 14 6.1 GKI line:
- Pixel 8a: `android-gs-akita-6.1-android16`
- Pixel Tablet: `android-gs-tangorpro-6.1-android16`

This gives the project a documented starting point for kernel and device integration research. It does **not** mean that one device image can be used on the other, that their vendor components are interchangeable, or that all hardware functions are automatically supported by a custom SUPY build.

Official references:
- AOSP Pixel kernel guide: https://source.android.com/docs/setup/build/building-pixel-kernels
- AOSP reference boards and device-specific binary guidance: https://source.android.com/docs/setup/create/devices
- Pixel 8a specifications: https://support.google.com/pixelphone/answer/7158570
- Pixel Tablet specifications: https://support.google.com/googlepixeltablet/answer/13555146
- Android GSI releases and validation information: https://developer.android.com/topic/generic-system-image/releases

## 3. Candidate comparison

| Attribute | Pixel 8a phone candidate | Pixel Tablet candidate |
|---|---|---|
| Device codename | `akita` | `tangorpro` |
| SoC | Google Tensor G3 | Google Tensor G2 |
| RAM | 8 GB | 8 GB |
| Display | 6.1-inch OLED, 1080 × 2400, up to 120 Hz | 10.95-inch LCD, 2560 × 1600 |
| Kernel documentation | Pixel GKI branch listed | Pixel GKI branch listed |
| Main test focus | Telephony, sensors, camera, battery, compact UI | Large-screen UI, multi-window, stylus, dock/peripherals |
| Important limitation | Vendor-specific firmware and proprietary components still matter | Different SoC and vendor implementation; not a phone hardware substitute |

The different Tensor generations mean this pair is **not** a shared-chipset platform. It is useful for validating two form factors, not for proving that one hardware configuration will scale across OEM devices.

## 4. Architecture consequence

Use a shared SUPY platform with device-specific configuration and hardware abstraction:

```text
SUPY OS shared platform
  ├── shared framework and system services
  ├── shared design system and adaptive UI foundations
  ├── shared security/update policy
  ├── phone product configuration
  │     └── phone-specific HAL, kernel, firmware, radio and sensors
  └── tablet product configuration
        └── tablet-specific HAL, kernel, firmware, display and peripherals
```

The phone and tablet experiences should share:
- Account, settings, accessibility, privacy, update, and notification concepts.
- Design tokens, typography, iconography, motion rules, and core navigation patterns.
- Cloud and on-device AI interfaces, with explicit capability permissions.

They may differ in:
- Navigation layout and information density.
- Multi-window and desktop-mode behavior.
- Telephony and mobile-network services.
- Camera/sensor/peripheral integration.
- Power, memory, thermal, and display budgets.

## 5. Build feasibility and cost reality

AOSP's current build requirements document specifies a 64-bit x86 Linux workstation, at least 400 GB of free disk space, and at least 64 GB RAM for a full source checkout and build.

Therefore:
- A full AOSP build should not be promised as a zero-cost GitHub Actions workflow.
- GitHub remains the source-control and review home, not the assumed full Android build machine.
- Start with architecture work, UI prototypes, automated static checks, and emulator/Cuttlefish exploration where a suitable host is available.
- Before a real hardware build, secure access to a suitable Linux build host and verify its storage, RAM, CPU, network, and artifact-retention budget.
- Cloud build machines may create recurring costs; estimate them before enabling large jobs.

Official build requirements: https://source.android.com/docs/setup/start/requirements

## 6. Device-specific prerequisites

Before selecting a device for a real SUPY image, verify all of the following for the exact model and hardware revision:
- Bootloader unlock policy and whether the device can be safely restored.
- Matching AOSP platform and kernel combination.
- Required factory/vendor images and proprietary binary availability.
- Kernel source, device tree, modules, and build instructions.
- HAL and firmware dependencies for display, audio, camera, sensors, GPU, Wi-Fi, Bluetooth, USB, charging, and (for phones) modem/IMS/telephony.
- Verified Boot, rollback protection, recovery, and update behavior.
- Current security support and practical maintenance path.
- License and redistribution terms for every vendor component.

AOSP's general documentation explicitly notes that hardware builds need device-specific proprietary libraries/binaries; a generic AOSP checkout alone is not sufficient for a real device.

## 7. OEM commercial target is a separate decision

Pixel devices are development references only. SUPY's commercial OEM target must be selected with a prospective manufacturer or ODM based on:
- Written BSP and long-term source access.
- Kernel and driver maintenance commitments.
- Firmware redistribution rights.
- Cellular certification and regional band requirements.
- Secure boot and signing-key ownership model.
- Component availability and lifecycle.
- Per-device cost, thermal design, battery, RAM, storage, and display.
- A supportable update lifecycle.

For commercial scale, prefer an OEM platform where the same supported SoC family and BSP can cover phone and tablet variants, if the manufacturer's product roadmap allows it. This is a procurement and partnership requirement, not something assumed from the Pixel pair.

## 8. Phased validation plan

### Gate A — No-purchase research
- Review AOSP kernel branches and matching platform combinations.
- Check availability of official device images and binary packages.
- Map all required hardware subsystems.
- Estimate build-host requirements and cost.
- Do not flash a personal or primary-use device.

### Gate B — Software-only foundation
- Define adaptive UI behavior for compact, medium, and expanded widths.
- Define common platform interfaces and device configuration boundaries.
- Build design prototypes and tests independently from device-specific binaries.
- Explore Cuttlefish/emulator-based workflows on a suitable host.

### Gate C — One phone reference
- Only proceed when the exact device is available, restorable, and supported by the required vendor material.
- Validate boot, display, touch, audio, Wi-Fi, Bluetooth, sensors, charging, suspend/resume, and phone-only modem functions.
- Record failures and test evidence.

### Gate D — One tablet reference
- Repeat the qualification process for the tablet.
- Validate large-screen layouts, rotation, multi-window, keyboard/mouse, stylus where supported, dock/peripherals where applicable, and power behavior.

### Gate E — OEM platform selection
- Compare partner BSP access and lifecycle support.
- Select a commercial reference platform only after vendor documentation and support commitments are available.

## 9. Recommendation

Adopt Pixel 8a and Pixel Tablet as **provisional research/reference candidates**, not mandatory purchases and not the final OEM target.

The next action is to verify exact binary availability, build combinations, local availability/cost, and a suitable Linux build environment. No device flashing or hardware purchase is authorized by this document.
